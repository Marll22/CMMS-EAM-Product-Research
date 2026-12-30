# On-Premise WebTMA Mobile Instructions

- **Source URL:** https://knowledgebase.tmasystems.net/hc/en-us/articles/42977576556429-On-Premise-WebTMA-Mobile-Instructions
- **Source Type:** Official Vendor
- **Format:** Zendesk Help Center API
- **Retrieved:** 2026-12-23

---

The following article is also in the attached .pdf file. It is intended for use by clients with on-premise installations of WebTMA. It includes information about Distribution and Configuration with additional information about MDM solutions.

TMA distributes Apple iOS/iPadOS and Google Android versions of the WebTMA mobile app for use by clients with on-premise installations of WebTMA.

# Distribution

## iOS/iPadOS

The iOS/iPadOS app is distributed through Apple Business Manager (ABM). Note that Apple Business Manager and Apple School Manager are interchangeable for the purposes of this document. Your organization must have an ABM account, and you must provide TMA with your ABM organization identifier. Then TMA can make the app available within your ABM instance. Then you can proceed to distribute those licenses either with or without an MDM solution.

## Android

The Android version is distributed as a signed binary in both AAB and APK format. TMA will provide you with the actual files for installation, available here .

## Configuration

The mobile app supports the following managed app configuration values that can be set through MDM:

### clientUrl

- Purpose : Specifies the WebTMA server URL that the app will connect to
- Behavior : When set via MDM, this value will override any manually entered URL
- Format : Must be a valid HTTPS URL pointing to your WebTMA instance
- Note : The app monitors for changes to this value and will update automatically

# Reference MDM Solution - Microsoft Intune

For reference, we provide basic steps for installing and configuring the WebTMA mobile app in Microsoft Intune . The steps are accurate as of mid-2025. Microsoft Intune may change. The details of your particular MDM solution may differ.

## Administrator Setup

Before users can enroll their devices, the IT administrator must complete these steps in Microsoft Intune:

- Add Users: Navigate to Users > All users Click “+ New user” or sync from Active Directory Ensure users have appropriate licenses assigned (Intune or Microsoft 365 license)
- Navigate to Users > All users
- Click “+ New user” or sync from Active Directory
- Ensure users have appropriate licenses assigned (Intune or Microsoft 365 license)
- Create User Groups (Optional but recommended): Navigate to Groups > All groups Click “+ New group” to create groups for WebTMA mobile users Add appropriate users to the group
- Navigate to Groups > All groups
- Click “+ New group” to create groups for WebTMA mobile users
- Add appropriate users to the group
- Configure Enrollment Restrictions (Optional): Navigate to Devices > Enrollment restrictions Set device type restrictions if needed Configure device limit restrictions per user
- Navigate to Devices > Enrollment restrictions
- Set device type restrictions if needed
- Configure device limit restrictions per user
- Set Up Compliance Policies (Recommended): Navigate to Devices > Compliance policies Create policies for Android and iOS/iPadOS Define minimum OS versions and security requirements
- Navigate to Devices > Compliance policies
- Create policies for Android and iOS/iPadOS
- Define minimum OS versions and security requirements
- Enable Device Enrollment: For iOS: Configure Apple MDM Push certificate For Android: Ensure Android enrollment is enabled
- For iOS: Configure Apple MDM Push certificate
- For Android: Ensure Android enrollment is enabled

## Adding Devices

### iOS/iPadOS Device Enrollment

To enroll an iOS/iPadOS device in Microsoft Intune:

- Open the App Store
- Search for and install “Microsoft Intune Company Portal”
- Open the Company Portal app
- Sign in with your work account credentials
- Follow the prompts to install the management profile
- Go to Settings > General > VPN & Device Management
- Tap the management profile and select “Trust”
- Return to Company Portal to complete enrollment

### Android Device Enrollment

To enroll an Android device in Microsoft Intune:

- Open the Google Play Store
- Search for and install “Microsoft Intune Company Portal”
- Open the Company Portal app
- Sign in with your work account credentials
- Follow the on-screen prompts to complete enrollment
- Accept any required permissions and device management policies

### Installing Apps

### iOS/iPadOS

Once the iOS/iPadOS device is enrolled in Microsoft Intune and the app is available through Apple Business Manager:

- Automatic Installation (Recommended): In Microsoft Intune admin center: Navigate to Apps > All apps Click “+ Add” and select “iOS/iPadOS store app” Search for “WebTMA” in the available apps Select the WebTMA app from your Apple Business Manager catalog Configure app information: Name: WebTMA Mobile Description: WebTMA mobile application for work order management Publisher: TMA Systems Set assignment requirements: Minimum OS: iOS/iPadOS 14.0 Applicable device types: iPhone, iPad Assign to groups: Select “Required” for automatic installation Choose your WebTMA users group Review and create the app deployment
- In Microsoft Intune admin center: Navigate to Apps > All apps Click “+ Add” and select “iOS/iPadOS store app” Search for “WebTMA” in the available apps Select the WebTMA app from your Apple Business Manager catalog Configure app information: Name: WebTMA Mobile Description: WebTMA mobile application for work order management Publisher: TMA Systems Set assignment requirements: Minimum OS: iOS/iPadOS 14.0 Applicable device types: iPhone, iPad Assign to groups: Select “Required” for automatic installation Choose your WebTMA users group Review and create the app deployment
- Navigate to Apps > All apps
- Click “+ Add” and select “iOS/iPadOS store app”
- Search for “WebTMA” in the available apps
- Select the WebTMA app from your Apple Business Manager catalog
- Configure app information: Name: WebTMA Mobile Description: WebTMA mobile application for work order management Publisher: TMA Systems
- Name: WebTMA Mobile
- Description: WebTMA mobile application for work order management
- Publisher: TMA Systems
- Set assignment requirements: Minimum OS: iOS/iPadOS 14.0 Applicable device types: iPhone, iPad
- Minimum OS: iOS/iPadOS 14.0
- Applicable device types: iPhone, iPad
- Assign to groups: Select “Required” for automatic installation Choose your WebTMA users group
- Select “Required” for automatic installation
- Choose your WebTMA users group
- Review and create the app deployment
- User-Initiated Installation: After app assignment, users can: Open the Company Portal app on their device Navigate to the Apps section Find WebTMA in the available apps list Tap “Install” to download and install the app The app will appear on the device home screen once installed
- After app assignment, users can: Open the Company Portal app on their device Navigate to the Apps section Find WebTMA in the available apps list Tap “Install” to download and install the app The app will appear on the device home screen once installed
- Open the Company Portal app on their device
- Navigate to the Apps section
- Find WebTMA in the available apps list
- Tap “Install” to download and install the app
- The app will appear on the device home screen once installed

## Android

### AAB (Android App Bundle)

The AAB format is designed for distribution through Google Play Store or managed app stores:

- For MDM Distribution (Recommended): Upload the .aab file to your MDM solution’s app catalog In Microsoft Intune: Navigate to Apps > All apps > + Add Select “Line-of-business app” as the app type Upload the AAB file Configure app information and requirements Assign to appropriate user groups
- Upload the .aab file to your MDM solution’s app catalog
- In Microsoft Intune: Navigate to Apps > All apps > + Add Select “Line-of-business app” as the app type Upload the AAB file Configure app information and requirements Assign to appropriate user groups
- Navigate to Apps > All apps > + Add
- Select “Line-of-business app” as the app type
- Upload the AAB file
- Configure app information and requirements
- Assign to appropriate user groups
- For Google Play Console (Private Channel): Sign in to Google Play Console Create a private app listing Upload the AAB file to the release track Distribute through your organization’s managed Google Play
- Sign in to Google Play Console
- Create a private app listing
- Upload the AAB file to the release track
- Distribute through your organization’s managed Google Play

### APK (Android Package)

The APK format allows direct installation on devices:

- Direct Installation: Transfer the .apk file to the device via: Email attachment Direct download link USB transfer File sharing service
- Transfer the .apk file to the device via: Email attachment Direct download link USB transfer File sharing service
- Email attachment
- Direct download link
- USB transfer
- File sharing service
- Installation Steps: On the device, navigate to Settings > Security Enable “Unknown sources” or “Install unknown apps” for the file manager or browser Locate the downloaded APK file Tap to install and follow prompts After installation, disable “Unknown sources” for security
- On the device, navigate to Settings > Security
- Enable “Unknown sources” or “Install unknown apps” for the file manager or browser
- Locate the downloaded APK file
- Tap to install and follow prompts
- After installation, disable “Unknown sources” for security
- MDM Distribution: Upload the .apk file to your MDM solution Deploy as a managed app with automatic installation No need to enable “Unknown sources” when deployed via MDM
- Upload the .apk file to your MDM solution
- Deploy as a managed app with automatic installation
- No need to enable “Unknown sources” when deployed via MDM

### Configuring Apps

To configure the WebTMA mobile app settings in Microsoft Intune:

- Navigate to App Configuration: Sign in to the Microsoft Endpoint Manager admin center Go to Apps > App configuration policies Click “+ Add” and select “Managed devices”
- Sign in to the Microsoft Endpoint Manager admin center
- Go to Apps > App configuration policies
- Click “+ Add” and select “Managed devices”
- Create Configuration Policy: Name: Enter a descriptive name (e.g., “WebTMA Mobile Configuration”) Platform: Select the platform (Android or iOS/iPadOS) Profile type: Select “All profile types” Targeted app: Select the WebTMA mobile app from your app list
- Name: Enter a descriptive name (e.g., “WebTMA Mobile Configuration”)
- Platform: Select the platform (Android or iOS/iPadOS)
- Profile type: Select “All profile types”
- Targeted app: Select the WebTMA mobile app from your app list
- Add Configuration Settings: For Android: In the “Configuration settings” section, select “Use configuration designer” Click “Add” to add a configuration key Configuration key: clientUrl Value type: String Configuration value: Enter your WebTMA server URL (e.g., https://example.company.com) For iOS/iPadOS: In the “Configuration settings” section, select “Use configuration designer” Click “Add” to add a configuration key Configuration key: clientUrl Value type: String Configuration value: Enter your WebTMA server URL (e.g., https://example.company.com)
- For Android: In the “Configuration settings” section, select “Use configuration designer” Click “Add” to add a configuration key Configuration key: clientUrl Value type: String Configuration value: Enter your WebTMA server URL (e.g., https://example.company.com)
- In the “Configuration settings” section, select “Use configuration designer”
- Click “Add” to add a configuration key
- Configuration key: clientUrl
- Value type: String
- Configuration value: Enter your WebTMA server URL (e.g., https://example.company.com)
- For iOS/iPadOS: In the “Configuration settings” section, select “Use configuration designer” Click “Add” to add a configuration key Configuration key: clientUrl Value type: String Configuration value: Enter your WebTMA server URL (e.g., https://example.company.com)
- In the “Configuration settings” section, select “Use configuration designer”
- Click “Add” to add a configuration key
- Configuration key: clientUrl
- Value type: String
- Configuration value: Enter your WebTMA server URL (e.g., https://example.company.com)
- Assign the Policy: Click “Next” to go to Assignments Select the user groups that should receive this configuration Under “Required,” click “+ Select groups to include” Choose your WebTMA mobile users group Click “Next” and then “Create”
- Click “Next” to go to Assignments
- Select the user groups that should receive this configuration
- Under “Required,” click “+ Select groups to include”
- Choose your WebTMA mobile users group
- Click “Next” and then “Create”
- Verify Deployment: The configuration will be applied when devices sync with Intune Users may need to close and reopen the app to see the changes The configured URL will override any manually entered URL in the app
- The configuration will be applied when devices sync with Intune
- Users may need to close and reopen the app to see the changes
- The configured URL will override any manually entered URL in the app