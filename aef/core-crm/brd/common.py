# -*- coding: utf-8 -*-
"""Shared helpers and verified URLs (FOUNDATION-CORE.md section 11) for the AEF Core CRM BRD."""

def S(sid, n, title, concl, inner):
    return (f'<section class="s" id="{sid}" data-n="{n}" data-t="{title}">'
            f'<h2><span class="n">{n}</span>{title}</h2><p class="concl">{concl}</p>{inner}</section>')

def T(head, rows, cls='stack'):
    h = ''.join(f'<th>{x}</th>' for x in head)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="tbl {cls}"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'

def ul(xs, cls=''):
    return f'<ul class="{cls}">' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul>'

HS = 'https://help.salesforce.com/s/articleView?'
U = {
 'pi': HS + 'language=en_US&id=sales.pipeline_inspection_metrics_and_fields.htm&type=5',
 'pi_ee': HS + 'id=release-notes.rn_sales_pipeline_inspection_enterprise_edition.htm&language=en_US&release=242&type=5',
 'fc': 'https://help.salesforce.com/apex/HTViewHelpDoc?id=forecasts3_forecast_types_overview.htm&language=en_us',
 'fc_def': HS + 'language=en_US&id=sales.forecasts3_definitions.htm&type=5',
 'path': HS + 'id=sf.path_create.htm&language=en_US&type=5',
 'df': HS + 'language=en_US&id=platform.dynamic_forms_overview.htm&type=5',
 'da': HS + 'id=sf.lightning_app_builder_create_dynamic_action.htm&language=en_US&type=5',
 'acr': HS + 'id=sales.shared_contacts_overview.htm&language=en_US&type=5',
 'ap': HS + 'language=en_US&id=sales.account_plans_setup.htm&type=5',
 'eac': HS + 'id=sales.einstein_sales_aac.htm&type=5',
 'se': HS + 'id=sales.high_velocity_sales.htm&type=5',
 'flow': HS + 'language=en_US&id=sf.flow_concepts_type.htm&type=5',
 'flowtr': HS + 'id=platform.flow_concepts_trigger.htm&type=5',
 'dash': HS + 'id=analytics.dashboards_create_lex.htm&type=5',
 'dyn': HS + 'id=analytics.dashboards_dynamic_lightning.htm&language=en_US&type=5',
 'slack': HS + 'id=platform.flow_ref_elements_actions_slack_send_message.htm&language=en_US&type=5',
 'sse': 'https://slack.com/help/articles/4426294050451-Slack-feature-and-plan-retirements',
 'tl': HS + 'id=sales.activity_timeline_parent.htm&type=5',
 'omni': HS + 'language=en_US&id=service.omnichannel_how_skills_based_routing_works.htm&type=5',
 'route': HS + 'id=service.omnichannel_add_route_action.htm&language=en&type=5',
 'omnienh': HS + 'id=service.omnichannel_std_vs_enhanced.htm&language=en_US&type=5',
 'cc': HS + 'id=sf.omnichannel_supervisor_intro.htm&language=en_US&type=5',
 'cctabs': HS + 'language=en_US&id=service.omnichannel_supervisor_tabs_intro.htm&type=5',
 'ent': HS + 'language=en_US&id=service.entitlements_milestones_parent.htm&type=5',
 'entbp': HS + 'language=en_US&id=entitlements_best_practices.htm&type=5',
 'sla': HS + 'language=en_US&id=service.entitlements_simplified_sla_setup_parent.htm&type=5',
 'console': HS + 'id=service.console_lex_service_intro.htm&type=5',
 'util': HS + 'id=service.console_lex_custom_utilities.htm&language=en_US',
 'e2c': HS + 'id=service.setting_up_email-to-case.htm&language=en_US&type=5',
 'kn': HS + 'id=service.knowledge_whatis.htm&language=en_US&type=5',
 'macro': HS + 'language=en_US&id=service.macros_create_lightning.htm&type=5',
 'qt': HS + 'id=service.quick_text_considerations.htm&language=en_US&type=5',
 'swarm': HS + 'id=release-notes.rn_swarming_ga.htm&language=en_US&release=240&type=5',
 'ar': 'https://help.salesforce.com/apex/HTViewHelpDoc?id=console_lex_guided_action_list_component.htm&language=en_us',
 'ecc': HS + 'id=sf.cc_service_what_is.htm&language=en_US',
 'tmpl': HS + 'language=en_US&id=experience.siteforce_commtemp_intro.htm&type=5',
 'lwr': 'https://developer.salesforce.com/docs/platform/exp-cloud-lwr/guide/intro-overview.html',
 'ss': HS + 'id=sf.networks_setting_light_users.htm&type=5&language=en_US',
 'sscheat': HS + 'language=en_US&id=sf.networks_sharing_CRM_data_cheatsheet.htm&type=5',
 'sg': HS + 'language=en_US&id=sf.networks_sharing_light_users.htm&type=5',
 'deua': HS + 'id=networks_DPUA.htm&language=en_US&type=5',
 'acctm': HS + 'id=sf.networks_account_management_overview.htm&language=en_US&type=5',
 'selfreg': HS + 'id=external_identity_login_discovery_create_config_self.htm&language=en_US&type=5',
 'guest': HS + 'id=platform.networks_secure_community.htm&type=5',
 'guestbp': HS + 'language=en_US&id=platform.networks_guest_profile_best_practices.htm&type=5',
 'lic': HS + 'id=platform.users_license_types_communities.htm&type=5',
 'liclim': HS + 'language=en_US&id=platform.networks_licenses_limitations.htm&type=5',
 'csf': HS + 'language=en_US&id=sf.rss_contact_support_form.htm&type=5',
 'knsite': HS + 'id=experience.networks_knowledge_access.htm&language=en_US&type=5',
 'aud': HS + 'language=en_US&id=sf.community_builder_page_visibilty_manage.htm&type=5',
 'fu': HS + 'id=sf.flow_ref_elements_screencmp_fileupload.htm&language=en_US&type=5',
 'flowsite': HS + 'language=en_US&id=platform.flow_distribute_external_community.htm&type=5',
 'cms': HS + 'id=release-notes.rn_experiences_enhanced.htm&language=en_US&release=240&type=5',
 'login': HS + 'language=en_US&id=sf.external_identity_login_discovery_login_types.htm&type=5',
}

def L(k, t):
    return f'<a href="{U[k]}">{t}</a>'

ART = {
 'brd': 'https://claude.ai/artifact/3xot3QfL6fDCAH1d1gddtp',
 'arch': 'https://claude.ai/artifact/Xg72ujvadbXcFMFYuHFzqq',
 'demo': 'https://claude.ai/artifact/9JxU9dNTNQv9ncwk9bFmWD',
 'guide': 'https://claude.ai/artifact/Wn61aEn9xDieFRusvhohC7',
 'issues': 'https://claude.ai/artifact/21rnsyazaRfHeUDEaMKvJn',
 'devops': 'https://claude.ai/artifact/6m3eBSWL1XY5pSXSE63vey',
 'd_brd': 'https://claude.ai/artifact/GLAafQE5jh4kQxWJ3uQXGi',
 'd_arch': 'https://claude.ai/artifact/9eC81v6fAGgyxw1yJCMjdk',
 'd_demo': 'https://claude.ai/artifact/YMqQ7HoFNbgNxmhVhh5rKs',
 'a_brd': 'https://claude.ai/artifact/3Jww41CEBuN5SNf4DgnAFk',
 'a_arch': 'https://claude.ai/artifact/Xfcj1uWhwbFTfXPV2Ab25B',
 'a_demo': 'https://claude.ai/artifact/9iL2UYPFcJH4tJLbaRVDnn',
 'a_issues': 'https://claude.ai/artifact/Wh3vrraChTc9tQsxWoBLvV',
 'a_devops': 'https://claude.ai/artifact/XCN94vqpweyvw96s1a7hvW',
}

def DEMO(route, text='See it in the demo'):
    return f'<a href="{ART["demo"]}#{route}">{text}</a>'

CLOUD = {'Sales': '#3b3fc0', 'Service': '#c41d17', 'Experience': '#6a3fcf'}
