#!/usr/bin/env python3
"""
Cisco CUCM Flex Plan 3.0 - License Consumption Guide
Professional PDF Generator using ReportLab
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch, mm, cm
from reportlab.lib.colors import HexColor, white, black
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table,
    TableStyle, PageBreak, KeepTogether, HRFlowable
)
from reportlab.pdfgen import canvas
from reportlab.lib.utils import simpleSplit
import os

# Cisco brand colors
CISCO_BLUE = HexColor('#049fd9')
CISCO_DARK = HexColor('#0d274d')
CISCO_LIGHT_BLUE = HexColor('#00bceb')
CISCO_GREEN = HexColor('#6cc04a')
CISCO_ORANGE = HexColor('#ff6b35')
CISCO_PURPLE = HexColor('#9b59b6')
CISCO_YELLOW = HexColor('#f39c12')
CISCO_PINK = HexColor('#e91e63')
CISCO_TEAL = HexColor('#1abc9c')
CISCO_GRAY = HexColor('#7f8c8d')
BG_LIGHT = HexColor('#f8fafc')
BORDER_LIGHT = HexColor('#e2ecf5')
TEXT_DARK = HexColor('#1a3a5c')
TEXT_MED = HexColor('#4a5568')
TEXT_LIGHT = HexColor('#6b7c93')



OUTPUT_FILE = '/projects/sandbox/Cisco-Licensing/CUCM_Flex_Plan_3.0_License_Guide.pdf'

class CiscoPDFTemplate:
    """Custom page template with Cisco branding"""
    
    def __init__(self):
        self.page_count = 0
    
    def on_page(self, canvas_obj, doc):
        self.page_count += 1
        canvas_obj.saveState()
        
        # Top bar
        canvas_obj.setFillColor(CISCO_DARK)
        canvas_obj.rect(0, A4[1] - 28, A4[0], 28, fill=1, stroke=0)
        
        # Gradient accent line below top bar
        canvas_obj.setFillColor(CISCO_LIGHT_BLUE)
        canvas_obj.rect(0, A4[1] - 32, A4[0] * 0.33, 4, fill=1, stroke=0)
        canvas_obj.setFillColor(CISCO_BLUE)
        canvas_obj.rect(A4[0] * 0.33, A4[1] - 32, A4[0] * 0.34, 4, fill=1, stroke=0)
        canvas_obj.setFillColor(CISCO_GREEN)
        canvas_obj.rect(A4[0] * 0.67, A4[1] - 32, A4[0] * 0.33, 4, fill=1, stroke=0)
        
        # CISCO logo text in top bar
        canvas_obj.setFillColor(white)
        canvas_obj.setFont('Helvetica-Bold', 14)
        canvas_obj.drawString(20, A4[1] - 20, 'CISCO')
        
        # Title in top bar
        canvas_obj.setFont('Helvetica', 9)
        canvas_obj.drawRightString(A4[0] - 20, A4[1] - 18, 
            'Collaboration Flex Plan 3.0 - License Consumption Guide')
        
        # Bottom bar
        canvas_obj.setFillColor(CISCO_DARK)
        canvas_obj.rect(0, 0, A4[0], 25, fill=1, stroke=0)
        
        # Page number
        canvas_obj.setFillColor(white)
        canvas_obj.setFont('Helvetica', 8)
        canvas_obj.drawRightString(A4[0] - 20, 9, f'Page {self.page_count}')
        canvas_obj.drawString(20, 9, 'Cisco Confidential')
        
        canvas_obj.restoreState()
    
    def on_first_page(self, canvas_obj, doc):
        canvas_obj.saveState()
        
        # Full dark background for cover
        canvas_obj.setFillColor(CISCO_DARK)
        canvas_obj.rect(0, 0, A4[0], A4[1], fill=1, stroke=0)
        
        # Accent gradient bar
        bar_y = A4[1] * 0.55
        canvas_obj.setFillColor(CISCO_LIGHT_BLUE)
        canvas_obj.rect(0, bar_y, A4[0] * 0.33, 5, fill=1, stroke=0)
        canvas_obj.setFillColor(CISCO_BLUE)
        canvas_obj.rect(A4[0] * 0.33, bar_y, A4[0] * 0.34, 5, fill=1, stroke=0)
        canvas_obj.setFillColor(CISCO_GREEN)
        canvas_obj.rect(A4[0] * 0.67, bar_y, A4[0] * 0.33, 5, fill=1, stroke=0)
        
        # CISCO Logo
        canvas_obj.setFillColor(CISCO_LIGHT_BLUE)
        canvas_obj.setFont('Helvetica-Bold', 48)
        canvas_obj.drawString(50, A4[1] - 100, 'CISCO')
        
        # Main title
        canvas_obj.setFillColor(white)
        canvas_obj.setFont('Helvetica-Bold', 28)
        canvas_obj.drawString(50, bar_y + 60, 'Unified Communications Manager')
        
        canvas_obj.setFont('Helvetica', 22)
        canvas_obj.drawString(50, bar_y + 30, 'License Consumption Guide')
        
        # Subtitle below bar
        canvas_obj.setFillColor(HexColor('#49e2ff'))
        canvas_obj.setFont('Helvetica', 16)
        canvas_obj.drawString(50, bar_y - 35, 'Collaboration Flex Plan 3.0')
        canvas_obj.drawString(50, bar_y - 60, 'CCW Part Numbers & Smart Licensing')
        
        # Description
        canvas_obj.setFillColor(HexColor('#8fbcd4'))
        canvas_obj.setFont('Helvetica', 11)
        canvas_obj.drawString(50, bar_y - 110, 
            'Complete guide to license consumption by device type,')
        canvas_obj.drawString(50, bar_y - 128, 
            'CCW part number reference, and non-technical explanations.')
        
        # Bottom info
        canvas_obj.setFillColor(HexColor('#5a8aaa'))
        canvas_obj.setFont('Helvetica', 9)
        canvas_obj.drawString(50, 60, 'Sources: Cisco Flex Plan 3.0 Data Sheet | CUCM Release 15 Licensing Guide')
        canvas_obj.drawString(50, 45, 'Content rephrased for compliance. Refer to official Cisco documentation for exact details.')
        
        canvas_obj.restoreState()



def build_styles():
    """Create custom paragraph styles"""
    styles = getSampleStyleSheet()
    
    styles.add(ParagraphStyle(
        'SectionHeader', parent=styles['Heading1'],
        fontSize=16, textColor=CISCO_DARK, spaceAfter=12, spaceBefore=20,
        fontName='Helvetica-Bold', borderPadding=5
    ))
    styles.add(ParagraphStyle(
        'SubHeader', parent=styles['Heading2'],
        fontSize=13, textColor=CISCO_BLUE, spaceAfter=8, spaceBefore=14,
        fontName='Helvetica-Bold'
    ))
    styles.add(ParagraphStyle(
        'BodyText2', parent=styles['Normal'],
        fontSize=9.5, textColor=TEXT_MED, spaceAfter=6, leading=13,
        fontName='Helvetica'
    ))
    styles.add(ParagraphStyle(
        'NoteBox', parent=styles['Normal'],
        fontSize=9, textColor=HexColor('#8a6d00'), spaceAfter=8, leading=12,
        fontName='Helvetica-Oblique', backColor=HexColor('#fff9e6'),
        borderColor=CISCO_YELLOW, borderWidth=1, borderPadding=8
    ))
    styles.add(ParagraphStyle(
        'TipBox', parent=styles['Normal'],
        fontSize=9, textColor=HexColor('#1e8449'), spaceAfter=8, leading=12,
        fontName='Helvetica', backColor=HexColor('#e8f8f5'),
        borderColor=CISCO_GREEN, borderWidth=1, borderPadding=8
    ))
    styles.add(ParagraphStyle(
        'CategoryHeader', parent=styles['Heading3'],
        fontSize=12, textColor=white, spaceAfter=6, spaceBefore=12,
        fontName='Helvetica-Bold', backColor=CISCO_BLUE, borderPadding=6
    ))
    return styles


def create_colored_badge(text, color):
    """Create colored badge text"""
    return f'<font color="{color}" size="8"><b>[{text}]</b></font>'


def make_flow_table(data, col_widths=None):
    """Create a styled table for device-to-license flow"""
    if col_widths is None:
        col_widths = [150, 200, 90, 100]
    
    t = Table(data, colWidths=col_widths, repeatRows=1)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), CISCO_DARK),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 8),
        ('FONTSIZE', (0, 1), (-1, -1), 8),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
        ('ALIGN', (0, 1), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('GRID', (0, 0), (-1, -1), 0.5, BORDER_LIGHT),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [white, BG_LIGHT]),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
    ]))
    return t


def make_ccw_table(data, col_widths=None):
    """Create a styled table for CCW part numbers"""
    if col_widths is None:
        col_widths = [95, 250, 70, 75]
    
    t = Table(data, colWidths=col_widths, repeatRows=1)
    style_cmds = [
        ('BACKGROUND', (0, 0), (-1, 0), CISCO_DARK),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 8),
        ('FONTSIZE', (0, 1), (-1, -1), 8),
        ('FONTNAME', (0, 1), (0, -1), 'Courier'),
        ('FONTNAME', (1, 1), (-1, -1), 'Helvetica'),
        ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('GRID', (0, 0), (-1, -1), 0.5, BORDER_LIGHT),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [white, BG_LIGHT]),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
    ]
    t.setStyle(TableStyle(style_cmds))
    return t



def build_document():
    """Build the complete PDF document"""
    styles = build_styles()
    story = []
    
    # Cover page (empty - drawn by first page template)
    story.append(Spacer(1, A4[1] - 100))
    story.append(PageBreak())
    
    # ===================== PAGE 2: How Licensing Works =====================
    story.append(Paragraph('How Does Licensing Work?', styles['SectionHeader']))
    story.append(Paragraph(
        'Every phone or device you connect to Cisco Unified Communications Manager (CUCM) '
        '"consumes" a license. The type of phone determines which license tier gets consumed. '
        'If a user has multiple devices, they need a higher-tier license.',
        styles['BodyText2']
    ))
    story.append(Spacer(1, 8))
    
    # Flow diagram as table
    flow_data = [
        ['Step 1', 'Step 2', 'Step 3', 'Step 4', 'Step 5'],
        ['You buy phones\n& services on CCW', 
         'Phones register\nto Call Manager',
         'CUCM counts\nlicenses used',
         'Reports to Cisco\nSmart Account',
         'You get\ncompliance status'],
    ]
    flow_t = Table(flow_data, colWidths=[95]*5)
    flow_t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), CISCO_BLUE),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 8),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('GRID', (0, 0), (-1, -1), 1, CISCO_LIGHT_BLUE),
        ('BACKGROUND', (0, 1), (-1, 1), HexColor('#e8f6fc')),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
    ]))
    story.append(flow_t)
    story.append(Spacer(1, 12))
    
    story.append(Paragraph(
        '<b>CCW = Cisco Commerce Workspace</b> - Where you order all Cisco products. '
        'Each item has a Part Number (like A-FLEX-P-EA). These map to specific licenses in your system.',
        styles['NoteBox']
    ))
    story.append(Spacer(1, 10))
    
    # License tiers
    story.append(Paragraph('License Tiers - Think of it Like a Menu', styles['SubHeader']))
    
    tiers_data = [
        ['Tier', 'Name', 'What It Covers', 'Devices/User', 'Example Phones'],
        ['Access', 'Basic Phones', 'Simple voice-only phones', '1', '3905, 6901, 7811, 7821, 9811, ATA'],
        ['Enhanced', 'Smart Phones', 'Full-featured IP phones + soft clients', '1', '7841, 7861, 8800s, 9800s, Jabber'],
        ['Professional', 'Power Users', 'Multiple devices per user, all features', 'Up to 10', 'All phones + Jabber + mobile'],
        ['Room', 'Video Devices', 'Conference room systems', 'Per device', 'Desk Pro G2, Board Pro, Room Kit'],
        ['Common Area', 'Shared Phones', 'Lobby, hallway, break room phones', 'Per phone', 'Any phone in shared space'],
    ]
    tiers_t = Table(tiers_data, colWidths=[60, 70, 145, 60, 150])
    tiers_t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), CISCO_DARK),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 8),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('GRID', (0, 0), (-1, -1), 0.5, BORDER_LIGHT),
        ('BACKGROUND', (0, 1), (0, 1), HexColor('#fff2ec')),
        ('BACKGROUND', (0, 2), (0, 2), HexColor('#e8f6fc')),
        ('BACKGROUND', (0, 3), (0, 3), HexColor('#edf9ed')),
        ('BACKGROUND', (0, 4), (0, 4), HexColor('#f5edf9')),
        ('BACKGROUND', (0, 5), (0, 5), HexColor('#fef6e6')),
        ('TEXTCOLOR', (0, 1), (0, 1), CISCO_ORANGE),
        ('TEXTCOLOR', (0, 2), (0, 2), CISCO_BLUE),
        ('TEXTCOLOR', (0, 3), (0, 3), CISCO_GREEN),
        ('TEXTCOLOR', (0, 4), (0, 4), CISCO_PURPLE),
        ('TEXTCOLOR', (0, 5), (0, 5), CISCO_YELLOW),
        ('FONTNAME', (0, 1), (0, -1), 'Helvetica-Bold'),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('ROWBACKGROUNDS', (1, 1), (-1, -1), [white, BG_LIGHT]),
    ]))
    story.append(tiers_t)
    story.append(Spacer(1, 10))
    
    story.append(Paragraph(
        '<b>Key Rule:</b> A higher license can always cover a lower one. '
        'If you have a Professional license but only use a basic phone, the Professional '
        'license substitutes for the Access requirement. No license wasted.',
        styles['TipBox']
    ))
    
    story.append(PageBreak())
    
    # ===================== PAGE 3: Device to License Flow =====================
    story.append(Paragraph('Which Phone Consumes Which License?', styles['SectionHeader']))
    story.append(Paragraph(
        'The table below shows every phone model and which license tier it requires when '
        'registered to CUCM. The CCW part number you ordered is shown where applicable.',
        styles['BodyText2']
    ))
    story.append(Spacer(1, 8))
    
    device_data = [
        ['Device / Category', 'Phone Models', 'CCW Part', 'License Consumed'],
        ['Old/Basic Phones', 'Cisco 3905, 6901, 7811, 7821,\n9811, ATA 186/187, Analog/Fax', 'A-FLEX-P-ACC\nA-FLEX-PL-ACCESS', 'ACCESS'],
        ['Lobby / Common Area', 'Any phone in shared spaces\n(reception, hallway, break room)', 'A-FLEX-P-CA\nA-FLEX-PL-COMMON', 'COMMON AREA'],
        ['7800 Series (Mid-Range)', 'Cisco 7841, 7861', 'A-FLEX-P-EA\n(from EA pool)', 'ENHANCED'],
        ['8800 Series (Advanced)', 'Cisco 8811, 8841, 8851,\n8861, 8875', 'A-FLEX-P-EA\n(from EA pool)', 'ENHANCED'],
        ['9800 Series (Next-Gen)', 'Cisco 9841, 9851, 9861, 9871', 'A-FLEX-P-EA\n(from EA pool)', 'ENHANCED'],
        ['9900 Series (Legacy)', 'Cisco 9951, 9971', 'A-FLEX-P-EA\n(from EA pool)', 'ENHANCED'],
        ['Jabber / Webex App', 'Jabber Win/Mac/iPhone/Android\nWebex App Calling', 'A-FLEX-J-AGT-RTU\n(CC agents)', 'ENHANCED'],
        ['DX Series', 'DX650, DX70, DX80', 'A-FLEX-P-EA\n(from EA pool)', 'ENHANCED'],
        ['Video Room Devices', 'Desk Pro G2, Board Pro 55/75,\nCodec Pro G2, Room Kit', 'A-FLEX-C-DEV-ENT', 'ROOM LICENSE'],
        ['TelePresence (Legacy)', 'MX Series, SX Series, TX Series,\nProfile Series', 'A-FLEX-C-DEV-ENT', 'ROOM LICENSE'],
        ['Multi-Device User', 'User with phone + Jabber\nlaptop + Jabber mobile (3+)', 'A-FLEX-P-EA\n(Professional)', 'PROFESSIONAL'],
    ]
    
    dev_t = make_flow_table(device_data, col_widths=[110, 155, 95, 95])
    
    # Add row colors for license types
    for i in range(1, len(device_data)):
        license_type = device_data[i][3]
        if 'ACCESS' in license_type:
            dev_t.setStyle(TableStyle([('TEXTCOLOR', (3, i), (3, i), CISCO_ORANGE),
                                       ('FONTNAME', (3, i), (3, i), 'Helvetica-Bold')]))
        elif 'COMMON' in license_type:
            dev_t.setStyle(TableStyle([('TEXTCOLOR', (3, i), (3, i), CISCO_YELLOW),
                                       ('FONTNAME', (3, i), (3, i), 'Helvetica-Bold')]))
        elif 'ENHANCED' in license_type:
            dev_t.setStyle(TableStyle([('TEXTCOLOR', (3, i), (3, i), CISCO_BLUE),
                                       ('FONTNAME', (3, i), (3, i), 'Helvetica-Bold')]))
        elif 'ROOM' in license_type:
            dev_t.setStyle(TableStyle([('TEXTCOLOR', (3, i), (3, i), CISCO_PURPLE),
                                       ('FONTNAME', (3, i), (3, i), 'Helvetica-Bold')]))
        elif 'PROFESSIONAL' in license_type:
            dev_t.setStyle(TableStyle([('TEXTCOLOR', (3, i), (3, i), CISCO_GREEN),
                                       ('FONTNAME', (3, i), (3, i), 'Helvetica-Bold')]))
    
    story.append(dev_t)
    story.append(Spacer(1, 12))
    
    story.append(Paragraph(
        '<b>Note:</b> In an Enterprise Agreement (EA), all Knowledge Workers get a Professional '
        'license automatically. The professional license substitutes down for Enhanced or Access '
        'requirements. You only need separate Access/Common Area licenses for phones beyond your EA allocation.',
        styles['NoteBox']
    ))
    
    story.append(PageBreak())
    return story


def build_ccw_pages(styles):
    """Build CCW part number reference pages"""
    story = []
    
    # ===================== PAGE 4: CCW Part Numbers =====================
    story.append(Paragraph('CCW Part Numbers - Complete Reference', styles['SectionHeader']))
    story.append(Paragraph(
        'Every part number from your Cisco Commerce order explained in plain language. '
        'The "Consumption" column shows whether it uses a license seat or is just infrastructure/support.',
        styles['BodyText2']
    ))
    story.append(Spacer(1, 8))
    
    # Core Flex
    story.append(Paragraph('Core Flex Subscription (The Main Contract)', styles['SubHeader']))
    core_data = [
        ['Part Number', 'What It Is (Plain English)', 'Your Notes', 'Consumption'],
        ['A-FLEX-3', 'Main Flex Plan 3.0 subscription agreement\n(the umbrella contract)', '', 'Container'],
        ['SVS-FLEX-SUPT-BAS', 'Basic technical support (Cisco TAC)\nCall Cisco when something breaks', '', 'Support'],
        ['A-FLEX-EAPL', 'Enterprise Agreement Platform License\nCovers all Knowledge Workers + 15% growth', '', 'Platform'],
    ]
    story.append(make_ccw_table(core_data))
    story.append(Spacer(1, 10))
    
    # Infrastructure
    story.append(Paragraph('Infrastructure & Platform (No User License Consumed)', styles['SubHeader']))
    infra_data = [
        ['Part Number', 'What It Is (Plain English)', 'Your Notes', 'Consumption'],
        ['A-FLEX-STD-CUBE', 'Border Element - gateway to outside calls\n(connects your phones to public network)', '', 'Infrastructure'],
        ['A-FLEX-SME-S', 'Session Manager - routes calls between\nmultiple CUCM clusters (large orgs)', '', 'Infrastructure'],
        ['A-FLEX-SRST-E', 'Branch survivability - backup if WAN\nlink to HQ goes down, phones still work', '', 'Infrastructure'],
        ['A-FLEX-SW-15-K9', 'CUCM Software Release 15 (encrypted)\nThe Call Manager application itself', '', 'Software'],
        ['A-SW-EXPWY-15X-K9', 'Expressway Software v15 - enables\nwork-from-home phone use without VPN', '', 'Software'],
        ['A-FLEX-EXP-RMS-S', 'Expressway RMS - B2B video calling\nto external organizations', 'B2B outside call', 'Add-on'],
    ]
    story.append(make_ccw_table(infra_data))
    story.append(Spacer(1, 10))
    
    # User Licenses
    story.append(Paragraph('User & Device Licenses (THESE GET CONSUMED)', styles['SubHeader']))
    story.append(Paragraph(
        '<b>This is where license consumption happens!</b> Every phone you plug in or user you '
        'create with a device will consume one of these licenses.',
        styles['TipBox']
    ))
    story.append(Spacer(1, 6))
    
    user_data = [
        ['Part Number', 'What It Is (Plain English)', 'Your Notes', 'Consumption'],
        ['A-FLEX-P-EA', 'Professional License per Knowledge Worker\nMultiple devices, all features, Jabber, mobility', '', '1 per KW'],
        ['A-FLEX-P-DEV', 'Extra device registration licenses\nWhen users exceed normal device count', '', 'Per Device'],
        ['A-FLEX-P-ACC', 'Access License - old/basic phones only\n(3905, 6901, 7811, 7821, ATA, analog)', 'Old phones', '1 per device'],
        ['A-FLEX-P-CA', 'Common Area / Lobby Phone License\nShared phones not assigned to a person', 'Lobby phone', '1 per phone'],
        ['A-FLEX-PL-COMMON', 'Extra Common Area licenses beyond\nthe 50% included in your EA', 'Extra phone', '1 per phone'],
        ['A-FLEX-PL-ACCESS', 'Extra Access licenses beyond\nthe 20% included in your EA', '', '1 per device'],
        ['A-FLEX-C-DEV-ENT', 'Cloud Device registration - video\nendpoints (Desk Pro, Board Pro, Room Kit)', 'Video devices', '1 per device'],
    ]
    story.append(make_ccw_table(user_data))
    
    story.append(PageBreak())
    
    # ===================== PAGE 5: Add-ons, CMS, Contact Center =====================
    story.append(Paragraph('Add-on Services & Features', styles['SubHeader']))
    addon_data = [
        ['Part Number', 'What It Is (Plain English)', 'Your Notes', 'Consumption'],
        ['A-FLEX-P-UCXN', 'Unity Connection - VOICEMAIL\nCallers leave messages when you miss calls', 'Voice mail', 'Per User'],
        ['A-FLEX-P-ER', 'Emergency Responder (E911)\nRoutes 911 calls with accurate location', 'Not being used', 'Add-on'],
        ['A-FLEX-MSG-ENT', 'Webex Messaging (team chat/files)\nLike Microsoft Teams messaging', 'Pkg', 'Package'],
        ['A-FLEX-FILESTG-ENT', 'Cloud file storage for Webex\nStores files shared in chat', 'Pkg', 'Package'],
        ['A-FLEX-PROPACK-ENT', 'Pro Pack - advanced admin analytics\nCompliance, DLP, detailed reporting', 'Pkg', 'Package'],
    ]
    story.append(make_ccw_table(addon_data))
    story.append(Spacer(1, 12))
    
    # CMS
    story.append(Paragraph('Cisco Meeting Server (On-Premises Video Meetings)', styles['SubHeader']))
    cms_data = [
        ['Part Number', 'What It Is (Plain English)', 'Your Notes', 'Consumption'],
        ['A-CMS', 'Meeting Server platform - hosts video\nmeetings on your own servers', '', 'Platform'],
        ['A-CMS-CUSTOM', 'Custom branding for meetings\n(company logo, branded experience)', 'Customization', 'Add-on'],
        ['A-CMS-SNAPSHOT', 'Meeting snapshots for compliance\nor reference purposes', 'Snapshot', 'Add-on'],
        ['A-CMS-SMP-S', 'Personal meeting room licenses\nEach user gets their own meeting room', 'Main meeting', 'Per User'],
        ['A-CMS-EA-EC', 'Enterprise meeting license per user\nFull meeting features for each person', 'User meeting', 'Per User'],
        ['A-CMS-EA-EC-S', 'Enterprise meeting subscription wrapper', 'Pkg', 'Package'],
        ['A-CMS-CUSTOM-S', 'Customization subscription', 'Pkg', 'Package'],
        ['A-CMS-REC-PORTS-S', 'Recording/streaming ports\n1 port = 1 simultaneous recording', 'Recording/stream', 'Per Port'],
        ['A-FLEX-EXP-RMS-S', 'Expressway for CMS external access\nLets outside people join your meetings', 'Pkg', 'Add-on'],
        ['SVS-CMS-SUPT-BAS', 'Meeting Server support contract', 'Support', 'Support'],
    ]
    story.append(make_ccw_table(cms_data))
    
    story.append(PageBreak())
    
    # Contact Center
    story.append(Paragraph('Contact Center (Call Center Licenses)', styles['SubHeader']))
    story.append(Paragraph(
        '<b>These are SEPARATE from regular phone licenses.</b> Contact Center licenses are for '
        'agents handling customer calls in a queue-based call center environment.',
        styles['NoteBox']
    ))
    story.append(Spacer(1, 6))
    
    cc_data = [
        ['Part Number', 'What It Is (Plain English)', 'Your Notes', 'Consumption'],
        ['A-FLEX-CC', 'Flex Contact Center subscription\nEnables IVR, queues, agent desktops', 'Contact center', 'CC License'],
        ['SVS-FLEX-SUPT-BAS', 'Contact Center basic support\n(separate from main calling support)', '', 'Support'],
        ['A-FLEX-J-AGT-RTU', 'Jabber Agent Right-to-Use\nAgents use Jabber as softphone', '', 'Per Agent'],
        ['A-FLEX-05-12.5-K9', 'UCCX Software 12.5 (encrypted)\nRuns IVR scripts and call queues', '', 'Software'],
        ['A-FLEX-PJX-SVR12.5', 'UCCX Server License\nOne per server node', '', 'Per Server'],
        ['A-FLEX-PJXPAGT12.5', 'Premium Agent License\nPer-seat license for each agent', '', 'Per Agent'],
        ['A-FLEX-PJXPC', 'Concurrent Agent License\nMax simultaneous logged-in agents', '', 'Per Concurrent'],
    ]
    story.append(make_ccw_table(cc_data))
    story.append(Spacer(1, 12))
    
    # Third party
    story.append(Paragraph('Third-Party & Add-on Products', styles['SubHeader']))
    tp_data = [
        ['Part Number', 'What It Is (Plain English)', 'Your Notes', 'Consumption'],
        ['SP-IMAGICLE', 'Imagicle - 3rd party app\n(attendant console, recording, analytics)', '', 'Third-Party'],
        ['IM-A-SP-GH-CRC', 'Imagicle Call Recording Compliance\nRecords calls for legal/regulatory needs', '', 'Third-Party'],
        ['IM-A-SP-GH-ACP', 'Imagicle Attendant Console Pro\nReceptionist call management tool', '', 'Third-Party'],
    ]
    story.append(make_ccw_table(tp_data))
    
    story.append(PageBreak())
    return story



def build_rules_and_example(styles):
    """Build key rules and example pages"""
    story = []
    
    # ===================== Key Rules =====================
    story.append(Paragraph('Key Rules Everyone Should Know', styles['SectionHeader']))
    story.append(Spacer(1, 6))
    
    rules = [
        ('Phone Type = License Tier', 
         'The phone model determines the minimum license. A Cisco 8851 always needs Enhanced. You cannot register an 8800 series on a cheap Access license.'),
        ('More Devices = Bigger License', 
         '1 device = Enhanced is enough. 2 devices = Enhanced Plus required. 3+ devices = Professional (CUWL). Most EA users get Professional automatically.'),
        ('License Substitution', 
         'A higher license covers lower needs. Spare Professional licenses can cover Enhanced or Access devices. Cisco Smart Account manages this automatically.'),
        ('Video Rooms = Separate License', 
         'Conference room devices (Desk Pro, Board Pro, Codec Pro) use a separate TelePresence Room license. Not from your user pool - it is per device.'),
        ('No Device = No License Consumed', 
         'Just adding a user to CUCM does NOT use a license. Only assigning a phone or enabling Mobility (Single Number Reach) consumes one.'),
        ('Contact Center is Separate', 
         'CC agent licenses (A-FLEX-CC, PJXPC, PJXPAGT) are separate from phone licenses. An agent needs BOTH a phone license AND a CC agent license.'),
    ]
    
    rules_data = [['Rule', 'Explanation']]
    for rule, explanation in rules:
        rules_data.append([rule, explanation])
    
    rules_t = Table(rules_data, colWidths=[130, 360])
    rules_t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), CISCO_DARK),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 8.5),
        ('FONTNAME', (0, 1), (0, -1), 'Helvetica-Bold'),
        ('FONTNAME', (1, 1), (1, -1), 'Helvetica'),
        ('TEXTCOLOR', (0, 1), (0, -1), CISCO_BLUE),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('GRID', (0, 0), (-1, -1), 0.5, BORDER_LIGHT),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [white, BG_LIGHT]),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(rules_t)
    story.append(Spacer(1, 14))
    
    # EA Entitlements
    story.append(Paragraph('Your Enterprise Agreement - What is Included vs Add-ons', styles['SubHeader']))
    
    ea_data = [
        ['Included in EA (A-FLEX-EAPL)', 'Ordered as Extras (Add-ons)'],
        ['Professional license for every KW\n'
         '15% growth allowance\n'
         'Common Area at 50% of KW count\n'
         'Access licenses at 20% of KW count\n'
         'Jabber clients (with Professional)\n'
         'Webex App messaging\n'
         'Mobile & Remote Access (Expressway)',
         'A-FLEX-P-UCXN - Voicemail\n'
         'A-FLEX-P-CA - Extra lobby phones\n'
         'A-FLEX-PL-COMMON - Extra common area\n'
         'A-FLEX-C-DEV-ENT - Video room devices\n'
         'A-CMS-* - Meeting Server licenses\n'
         'A-FLEX-CC - Contact Center\n'
         'SP-IMAGICLE - Third-party tools'],
    ]
    ea_t = Table(ea_data, colWidths=[245, 245])
    ea_t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, 0), CISCO_BLUE),
        ('BACKGROUND', (1, 0), (1, 0), CISCO_ORANGE),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 8.5),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('GRID', (0, 0), (-1, -1), 0.5, BORDER_LIGHT),
        ('BACKGROUND', (0, 1), (0, 1), HexColor('#e8f6fc')),
        ('BACKGROUND', (1, 1), (1, 1), HexColor('#fff2ec')),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
    ]))
    story.append(ea_t)
    story.append(Spacer(1, 14))
    
    # Example
    story.append(Paragraph('Real-World Example: License Consumption', styles['SubHeader']))
    story.append(Paragraph(
        'Below shows how different users and locations in a typical organization consume licenses:',
        styles['BodyText2']
    ))
    story.append(Spacer(1, 6))
    
    example_data = [
        ['User / Location', 'Device(s)', 'CCW Part Used', 'License Consumed'],
        ['john.smith (KW)', 'Cisco 8851 + Jabber Win + Jabber iPhone', 'A-FLEX-P-EA', 'PROFESSIONAL'],
        ['jane.doe (KW)', 'Cisco 9861 (single device)', 'A-FLEX-P-EA', 'ENHANCED*'],
        ['reception-desk', 'Cisco 8841 (lobby)', 'A-FLEX-P-CA', 'COMMON AREA'],
        ['hallway-2F', 'Cisco 7811 (old phone)', 'A-FLEX-P-ACC', 'ACCESS'],
        ['conf-room-A', 'Cisco Board Pro 75 G2', 'A-FLEX-C-DEV-ENT', 'ROOM LICENSE'],
        ['ceo-office', 'Cisco Desk Pro G2', 'A-FLEX-C-DEV-ENT', 'ROOM LICENSE'],
        ['agent.sarah (CC)', 'Jabber (softphone for call center)', 'A-FLEX-PJXPAGT12.5', 'CC AGENT + ENHANCED'],
        ['breakroom-fax', 'ATA 187 (analog fax)', 'A-FLEX-PL-COMMON', 'ACCESS'],
    ]
    
    ex_t = Table(example_data, colWidths=[90, 170, 105, 115])
    ex_t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), CISCO_DARK),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 8),
        ('FONTNAME', (0, 1), (0, -1), 'Helvetica-Bold'),
        ('FONTNAME', (1, 1), (-1, -1), 'Helvetica'),
        ('FONTNAME', (2, 1), (2, -1), 'Courier'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('GRID', (0, 0), (-1, -1), 0.5, BORDER_LIGHT),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [white, BG_LIGHT]),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(ex_t)
    story.append(Spacer(1, 8))
    
    story.append(Paragraph(
        '*Jane has a Professional license (A-FLEX-P-EA) because she is a Knowledge Worker, but her '
        'single 9861 phone only needs Enhanced. The Professional license substitutes for the Enhanced '
        'requirement - she has room to add more devices later without ordering new licenses.',
        styles['NoteBox']
    ))
    
    return story


def main():
    """Generate the PDF"""
    template = CiscoPDFTemplate()
    
    doc = SimpleDocTemplate(
        OUTPUT_FILE,
        pagesize=A4,
        leftMargin=30,
        rightMargin=30,
        topMargin=45,
        bottomMargin=35,
        title='Cisco CUCM Flex Plan 3.0 - License Consumption Guide',
        author='Cisco Collaboration',
        subject='CUCM License Consumption and CCW Part Number Reference',
    )
    
    styles = build_styles()
    
    # Build all sections
    story = build_document()
    story.extend(build_ccw_pages(styles))
    story.extend(build_rules_and_example(styles))
    
    # Build PDF
    doc.build(
        story,
        onFirstPage=template.on_first_page,
        onLaterPages=template.on_page
    )
    
    file_size = os.path.getsize(OUTPUT_FILE)
    print(f"PDF generated successfully: {OUTPUT_FILE}")
    print(f"File size: {file_size:,} bytes ({file_size//1024} KB)")


if __name__ == '__main__':
    main()
