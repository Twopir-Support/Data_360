"""Content for the AEF Core CRM demo guide. All names, IDs and figures come from FOUNDATION-CORE.md (§6, §8, §9, §10, §11)."""

D = 'https://claude.ai/artifact/9JxU9dNTNQv9ncwk9bFmWD'
BRD = 'https://claude.ai/artifact/3xot3QfL6fDCAH1d1gddtp'
ARCH = 'https://claude.ai/artifact/Xg72ujvadbXcFMFYuHFzqq'
ISS = 'https://claude.ai/artifact/21rnsyazaRfHeUDEaMKvJn'
DEV = 'https://claude.ai/artifact/6m3eBSWL1XY5pSXSE63vey'
GUIDE = 'https://claude.ai/artifact/Wn61aEn9xDieFRusvhohC7'
AF_DEMO = 'https://claude.ai/artifact/9iL2UYPFcJH4tJLbaRVDnn'

REL = [('AEF Core CRM – Business Requirements Document', BRD),
       ('AEF Core CRM – Solution Architecture', ARCH),
       ('AEF Core CRM – Salesforce Demo', D),
       ('AEF Core CRM demo · learning and presentation guide (this page)', GUIDE),
       ('AEF Core CRM · Potential Implementation Issues & Challenges', ISS),
       ('AEF Core CRM – Salesforce DevOps & Copado Implementation', DEV)]
PRIOR_D360 = [('Data 360 BRD', 'https://claude.ai/artifact/GLAafQE5jh4kQxWJ3uQXGi'),
              ('Data 360 Architecture', 'https://claude.ai/artifact/9eC81v6fAGgyxw1yJCMjdk'),
              ('Data 360 Demo', 'https://claude.ai/artifact/YMqQ7HoFNbgNxmhVhh5rKs')]
PRIOR_AF = [('Agentforce BRD', 'https://claude.ai/artifact/3Jww41CEBuN5SNf4DgnAFk'),
            ('Agentforce Architecture', 'https://claude.ai/artifact/Xfcj1uWhwbFTfXPV2Ab25B'),
            ('Agentforce Demo', AF_DEMO),
            ('Agentforce Issues', 'https://claude.ai/artifact/Wh3vrraChTc9tQsxWoBLvV'),
            ('Agentforce DevOps', 'https://claude.ai/artifact/XCN94vqpweyvw96s1a7hvW')]

# §11 verified URLs (first URL of each row unless noted)
U = {
 'pi': 'https://help.salesforce.com/s/articleView?language=en_US&id=sales.pipeline_inspection_metrics_and_fields.htm&type=5',
 'fc': 'https://help.salesforce.com/apex/HTViewHelpDoc?id=forecasts3_forecast_types_overview.htm&language=en_us',
 'fcdef': 'https://help.salesforce.com/s/articleView?language=en_US&id=sales.forecasts3_definitions.htm&type=5',
 'path': 'https://help.salesforce.com/s/articleView?id=sf.path_create.htm&language=en_US&type=5',
 'dynf': 'https://help.salesforce.com/s/articleView?language=en_US&id=platform.dynamic_forms_overview.htm&type=5',
 'dyna': 'https://help.salesforce.com/s/articleView?id=sf.lightning_app_builder_create_dynamic_action.htm&language=en_US&type=5',
 'acr': 'https://help.salesforce.com/s/articleView?id=sales.shared_contacts_overview.htm&language=en_US&type=5',
 'eac': 'https://help.salesforce.com/s/articleView?id=sales.einstein_sales_aac.htm&type=5',
 'flow': 'https://help.salesforce.com/s/articleView?language=en_US&id=sf.flow_concepts_type.htm&type=5',
 'dash': 'https://help.salesforce.com/s/articleView?id=analytics.dashboards_create_lex.htm&type=5',
 'dyndash': 'https://help.salesforce.com/s/articleView?id=analytics.dashboards_dynamic_lightning.htm&language=en_US&type=5',
 'slack': 'https://help.salesforce.com/s/articleView?id=platform.flow_ref_elements_actions_slack_send_message.htm&language=en_US&type=5',
 'elevate': 'https://slack.com/help/articles/4426294050451-Slack-feature-and-plan-retirements',
 'timeline': 'https://help.salesforce.com/s/articleView?id=sales.activity_timeline_parent.htm&type=5',
 'skills': 'https://help.salesforce.com/s/articleView?language=en_US&id=service.omnichannel_how_skills_based_routing_works.htm&type=5',
 'route': 'https://help.salesforce.com/s/articleView?id=service.omnichannel_add_route_action.htm&language=en&type=5',
 'omni': 'https://help.salesforce.com/s/articleView?id=service.omnichannel_std_vs_enhanced.htm&language=en_US&type=5',
 'cmd': 'https://help.salesforce.com/s/articleView?id=sf.omnichannel_supervisor_intro.htm&language=en_US&type=5',
 'ent': 'https://help.salesforce.com/s/articleView?language=en_US&id=service.entitlements_milestones_parent.htm&type=5',
 'sla': 'https://help.salesforce.com/s/articleView?language=en_US&id=service.entitlements_simplified_sla_setup_parent.htm&type=5',
 'console': 'https://help.salesforce.com/s/articleView?id=service.console_lex_service_intro.htm&type=5',
 'e2c': 'https://help.salesforce.com/s/articleView?id=service.setting_up_email-to-case.htm&language=en_US&type=5',
 'kn': 'https://help.salesforce.com/s/articleView?id=service.knowledge_whatis.htm&language=en_US&type=5',
 'macro': 'https://help.salesforce.com/s/articleView?language=en_US&id=service.macros_create_lightning.htm&type=5',
 'qt': 'https://help.salesforce.com/s/articleView?id=service.quick_text_considerations.htm&language=en_US&type=5',
 'swarm': 'https://help.salesforce.com/s/articleView?id=release-notes.rn_swarming_ga.htm&language=en_US&release=240&type=5',
 'anr': 'https://help.salesforce.com/apex/HTViewHelpDoc?id=console_lex_guided_action_list_component.htm&language=en_us',
 'ecc': 'https://help.salesforce.com/s/articleView?id=sf.cc_service_what_is.htm&language=en_US',
 'tmpl': 'https://help.salesforce.com/s/articleView?language=en_US&id=experience.siteforce_commtemp_intro.htm&type=5',
 'lwr': 'https://developer.salesforce.com/docs/platform/exp-cloud-lwr/guide/intro-overview.html',
 'ss': 'https://help.salesforce.com/s/articleView?id=sf.networks_setting_light_users.htm&type=5&language=en_US',
 'sscheat': 'https://help.salesforce.com/s/articleView?language=en_US&id=sf.networks_sharing_CRM_data_cheatsheet.htm&type=5',
 'sg': 'https://help.salesforce.com/s/articleView?language=en_US&id=sf.networks_sharing_light_users.htm&type=5',
 'deua': 'https://help.salesforce.com/s/articleView?id=networks_DPUA.htm&language=en_US&type=5',
 'acctmgmt': 'https://help.salesforce.com/s/articleView?id=sf.networks_account_management_overview.htm&language=en_US&type=5',
 'selfreg': 'https://help.salesforce.com/s/articleView?id=external_identity_login_discovery_create_config_self.htm&language=en_US&type=5',
 'guest': 'https://help.salesforce.com/s/articleView?id=platform.networks_secure_community.htm&type=5',
 'lic': 'https://help.salesforce.com/s/articleView?id=platform.users_license_types_communities.htm&type=5',
 'csf': 'https://help.salesforce.com/s/articleView?language=en_US&id=sf.rss_contact_support_form.htm&type=5',
 'knsite': 'https://help.salesforce.com/s/articleView?id=experience.networks_knowledge_access.htm&language=en_US&type=5',
 'aud': 'https://help.salesforce.com/s/articleView?language=en_US&id=sf.community_builder_page_visibilty_manage.htm&type=5',
 'upload': 'https://help.salesforce.com/s/articleView?id=sf.flow_ref_elements_screencmp_fileupload.htm&language=en_US&type=5',
 'login': 'https://help.salesforce.com/s/articleView?language=en_US&id=sf.external_identity_login_discovery_login_types.htm&type=5',
 'apex': 'https://developer.salesforce.com/docs/platform/apex-dev/references/apex-dev/apex-code-coverage-intro.html',
 'acctplan': 'https://help.salesforce.com/s/articleView?language=en_US&id=sales.account_plans_setup.htm&type=5',
}
