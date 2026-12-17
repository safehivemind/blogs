# Sources: Could Macs and iPhones with App Attest be the next permissionless TEE platform?

Each entry quotes the words of the draft it supports, then the source: the original link and an archived copy requested from the Wayback Machine from 16 to 17 December 2026 (for a page saved shortly before, the Wayback Machine returns that earlier copy), or the reason no copy was made. Links to code are pinned to a commit. `sources.json` holds the same entries with the exact quote strings and whether each was found in the fetched source text; `python3 check.py` refetches the sources, rechecks the quotes and rewrites this file.

Checked against the Google Doc as exported to markdown on 17 December 2026 (sha256 `1a1d2d949ae99f42b4af5b321d7e98f6e8ed4e918e586cf0f2664e1ec8607411`), the text published at safehivemind.com/posts/app-attest-devproof on that day; the export carries no revision id.

42 claims, 86 distinct source URLs, 83 archived. Claims with no public source are marked.

1. "Signal finds out which of your contacts use Signal inside an Intel SGX enclave"  
   Signal's 2017 post on private contact discovery describes running contact discovery in an Intel SGX enclave with remote attestation.
   - <https://signal.org/blog/private-contact-discovery/> ([archived copy](https://web.archive.org/web/20261217010914/https://signal.org/blog/private-contact-discovery/))

2. "Brave’s Leo assistant runs models in NEAR AI’s TEEs and checks their attestation"  
   Brave's post says Leo deploys models on NEAR AI's Nvidia-backed TEEs and that these TEEs produce attestation reports Brave verifies.
   - <https://brave.com/blog/browser-ai-tee/> ([archived copy](https://web.archive.org/web/20261217010945/https://brave.com/blog/browser-ai-tee/))

3. "as do a growing number of private inference services"  
   The Private Inference Observatory's history page tracks the attestations of private inference providers day by day.
   - <https://amiller.github.io/awesome-private-inference/history.html> ([archived copy](https://web.archive.org/web/20261217011020/https://amiller.github.io/awesome-private-inference/history.html))

4. "Shielded Labs is building zero-indexer, a TEE service that protects wallets’ network privacy"  
   The Zcash forum post, by Shielded Labs, Caution and others, announces zero-indexer as a TEE enclave service for Zcash users' network privacy.
   - <https://forum.zcashcommunity.com/t/zero-indexer-protecting-network-privacy-for-zcash-users/57113> ([archived copy](https://web.archive.org/web/20261217011150/https://forum.zcashcommunity.com/t/zero-indexer-protecting-network-privacy-for-zcash-users/57113))

5. "Most of these run on server processors from Intel or AMD or Nvidia GPUs."  
   No public source is cited for this summary. Signal's post names Intel SGX and Brave's names Nvidia GPUs; the Private Inference Observatory (entry 3) lists the providers' hardware.

6. "Apple introduced App Attest with iOS 14 in September 2020."  
   Apple's documentation lists DCAppAttestService as available from iOS 14.0. Apple's newsroom announced on 16 September 2020 that iOS 14 was available that day.
   - <https://developer.apple.com/documentation/devicecheck/dcappattestservice> ([archived copy](https://web.archive.org/web/20261217010744/https://developer.apple.com/documentation/devicecheck/dcappattestservice))
   - <https://www.apple.com/newsroom/2020/09/ios-14-is-available-today/> ([archived copy](https://web.archive.org/web/20261217010817/https://www.apple.com/newsroom/2020/09/ios-14-is-available-today/))

7. "The Secure Enclave generates a key for each install of the app, and Apple certifies that the key was made by that app on a genuine Apple device."  
   Apple's documentation says to generate a Secure Enclave key "for each user account on each device running your app", and that Apple certifies the key as belonging to a valid instance of the app. The same documentation says "App Attest can't definitively pinpoint a device with a compromised operating system".
   - <https://developer.apple.com/documentation/devicecheck/establishing-your-app-s-integrity> ([archived copy](https://web.archive.org/web/20261217011225/https://developer.apple.com/documentation/devicecheck/establishing-your-app-s-integrity))
   - <https://developer.apple.com/documentation/devicecheck> ([archived copy](https://web.archive.org/web/20261209135033/https://developer.apple.com/documentation/devicecheck))

8. "From Apple’s WWDC26 session “Secure your apps with App Attest”"  
   The figure is a slide from Apple's WWDC26 session 201, "Secure your apps with App Attest".
   - <https://developer.apple.com/videos/play/wwdc2026/201/> ([archived copy](https://web.archive.org/web/20261217012555/https://developer.apple.com/videos/play/wwdc2026/201/))

9. "its servers accept wallet requests only from World’s own app, so nobody can control a World wallet from other software."  
   World's attestation-gateway checks App Attest evidence on a server and fails closed unless the evidence names one of the accepted App IDs of World App's bundles. World's data-security post says World App runs device integrity checks.
   - <https://github.com/worldcoin/attestation-gateway/blob/e4597a286ed34834d9c7eb3ec476b969e201dcb8/attestation-gateway/src/apple/mod.rs> ([archived copy](https://web.archive.org/web/20261217011441/https://github.com/worldcoin/attestation-gateway/blob/e4597a286ed34834d9c7eb3ec476b969e201dcb8/attestation-gateway/src/apple/mod.rs))
   - <https://world.org/blog/world/understanding-world-data-security-practices> ([archived copy](https://web.archive.org/web/20261217011517/https://world.org/blog/world/age-verification-privacy-paradox?_rsc=DBTS_ldKR8WNwXWE))

10. "use App Attest this way too."  
   The Coinbase Developer Platform documentation describes App Attestation for developers' own apps built on its embedded wallets: it is enforced at login, so it covers every wallet action, and the backend checks the developer's Team ID and bundle ID. Anthropic's documentation describes App Attest for iOS and macOS apps calling the Claude API without an API key. Firebase App Check has a built-in App Attest provider. Among EU digital identity wallets, the German national EUDI wallet's architecture guidelines cover App Attest, the Dutch NL Wallet's iOS code calls DCAppAttestService, and Italy's IO app uses pagopa/io-react-native-integrity (App Attest on iOS) for its IT-Wallet.
   - <https://docs.cdp.coinbase.com/wallets/security-and-policies/app-attestation/overview> ([archived copy](https://web.archive.org/web/20261217011335/https://docs.cdp.coinbase.com/wallets/security-and-policies/app-attestation/overview))
   - <https://docs.cdp.coinbase.com/wallets/security-and-policies/app-attestation/ios> ([archived copy](https://web.archive.org/web/20261217011409/https://docs.cdp.coinbase.com/wallets/security-and-policies/app-attestation/ios))
   - <https://platform.claude.com/docs/en/manage-claude/app-attest> ([archived copy](https://web.archive.org/web/20261217011548/https://platform.claude.com/docs/en/manage-claude/app-attest))
   - <https://firebase.google.com/docs/app-check/ios/app-attest-provider> ([archived copy](https://web.archive.org/web/20261023114942/https://firebase.google.com/docs/app-check/ios/app-attest-provider))
   - <https://bmi.usercontent.opencode.de/eudi-wallet/wallet-development-documentation-public/v0.8.0/Guidelines/appAttestation/> ([archived copy](https://web.archive.org/web/20260808000616/https://bmi.usercontent.opencode.de/eudi-wallet/wallet-development-documentation-public/v0.8.0/Guidelines/appAttestation/))
   - <https://github.com/MinBZK/nl-wallet/blob/dcd2e708e1c685e1053506845305a85b69972112/wallet_core/wallet/platform_support/ios/PlatformSupport/AttestedKey/Bridge/AttestedKey.swift> ([archived copy](https://web.archive.org/web/20261217011753/https://github.com/MinBZK/nl-wallet/blob/dcd2e708e1c685e1053506845305a85b69972112/wallet_core/wallet/platform_support/ios/PlatformSupport/AttestedKey/Bridge/AttestedKey.swift))
   - <https://github.com/pagopa/io-app/blob/b0bca9a0a3d4eca12b7cb67902457f6513798ba6/apps/main-app/ts/features/itwallet/common/utils/itwIntegrityUtils.ts> ([archived copy](https://web.archive.org/web/20261217011827/https://github.com/pagopa/io-app/blob/b0bca9a0a3d4eca12b7cb67902457f6513798ba6/apps/main-app/ts/features/itwallet/common/utils/itwIntegrityUtils.ts))
   - <https://github.com/pagopa/io-react-native-integrity/blob/9163287d5348e7e444e44efef477f0cc7abf1a02/README.md> ([archived copy](https://web.archive.org/web/20261217014822/https://github.com/pagopa/io-react-native-integrity/blob/9163287d5348e7e444e44efef477f0cc7abf1a02/README.md))

11. "zkPassport proves facts about a passport holder from the passport's chip."  
   zkPassport's FAQ says it uses Play Integrity on Android and the App Attestation Service on Apple devices for face match. Its iOS face-match Noir circuit checks Apple's certificate chain and the app ID; its registry contract accepts only proofs whose public inputs match zkPassport's App ID hash.
   - <https://github.com/zkpassport/circuits/tree/0e0129557d3de9f6e172d906cdd20de27b3ecdf4/src/noir/bin/facematch/ios> ([archived copy](https://web.archive.org/web/20261217020225/https://github.com/zkpassport/circuits/tree/0e0129557d3de9f6e172d906cdd20de27b3ecdf4/src/noir/bin/facematch/ios))
   - <https://github.com/zkpassport/zkpassport-docs/blob/01a30178c0fbbe1d29ebf2b9f875b4c8b3d441ae/docs/faq.md> ([archived copy](https://web.archive.org/web/20261217020315/https://github.com/zkpassport/zkpassport-docs/blob/01a30178c0fbbe1d29ebf2b9f875b4c8b3d441ae/docs/faq.md))
   - <https://github.com/zkpassport/zkpassport-packages/blob/22369076e402ce6b86eaa980c9f66dc323c7c644/packages/registry-contracts/src/lib/AttestedId.sol> ([archived copy](https://web.archive.org/web/20261217020359/https://github.com/zkpassport/zkpassport-packages/blob/22369076e402ce6b86eaa980c9f66dc323c7c644/packages/registry-contracts/src/lib/AttestedId.sol))

12. "because before iOS 27 the attestation covered the app ID but not the code."  
   Apple's server-side validation steps compare the RP ID in the authenticator data with the SHA-256 of the App ID, which is the team ID prefix, a period and the bundle ID. Our repository's build rule reports that on iOS 18.5 the CDHash was reported outside the data Apple signs, while in the iOS 27.2 beta it is inside.
   - <https://developer.apple.com/documentation/devicecheck/validating-apps-that-connect-to-your-server> ([archived copy](https://web.archive.org/web/20261217012411/https://developer.apple.com/documentation/devicecheck/validating-apps-that-connect-to-your-server))
   - <https://github.com/safehivemind/app-attest-onchain/blob/87077744602b896e899b3944df3f6695abd41985/docs/build-rule.md> ([archived copy](https://web.archive.org/web/20261217015246/https://github.com/safehivemind/app-attest-onchain/blob/87077744602b896e899b3944df3f6695abd41985/docs/build-rule.md))

13. "we often use the terms from Intel SGX, MRENCLAVE (code pinning) and MRSIGNER (developer identity pinning)."  
   An SGX enclave report carries both mr_enclave and mr_signer. A TDX quote body carries mr_td, mr_config_id, mr_owner, mr_owner_config and the RTMRs for the trust domain, plus mr_seam and mr_signer_seam for Intel's TDX module; it has no signer field for the trust domain's own code (Google's go-tdx-guest quote format).
   - <https://github.com/google/go-tdx-guest/blob/ca18ab24accea729c075a7e1183a3b9101375561/proto/tdx.proto> ([archived copy](https://web.archive.org/web/20261217014613/https://github.com/google/go-tdx-guest/blob/ca18ab24accea729c075a7e1183a3b9101375561/proto/tdx.proto))

14. "Succinct's ZCAM proves in SP1, Succinct's zero-knowledge virtual machine, that a photo was signed by a key Apple attested for a camera app."  
   Succinct's ZCAM post says each photo is signed with a Secure Enclave key that App Attest binds to the ZCAM app. The SP1 program commits the photo hash, the app ID and Apple's root certificate.
   - <https://blog.succinct.xyz/introducing-zcam/> ([archived copy](https://web.archive.org/web/20261217012317/https://blog.succinct.xyz/introducing-zcam/))
   - <https://github.com/succinctlabs/zcam1-sdk/blob/0bfdf64ef8273eda5d6609eb90c5a3b15ef91617/programs/authenticity-ios/src/main.rs> ([archived copy](https://web.archive.org/web/20261217015751/https://github.com/succinctlabs/zcam1-sdk/blob/0bfdf64ef8273eda5d6609eb90c5a3b15ef91617/programs/authenticity-ios/src/main.rs))

15. "Several hackathon teams"  
   onchain-appattest (Sofiane Larbi, May 2024) checks App Attest in an SP1 program. drinKZ (ZK Hack Montréal, August 2024) checks it in a RISC Zero guest and mints readings as NFTs on Sepolia. MobiScale (ETHGlobal Cannes, July 2025, first place in the Mopro track per Mopro's blog) checks it in a RISC Zero guest. Testament's showcase page lists it as the 3rd-place winner of the ETHGlobal Trifecta TEE track (20 to 26 March 2025) and contains the quoted sentence.
   - <https://github.com/Sofianel5/onchain-appattest/blob/e47b18511a824cb292b7411eefabdd44fb883c90/appattest-circuits/program/src/attestation.rs> ([archived copy](https://web.archive.org/web/20261217014431/https://github.com/Sofianel5/onchain-appattest/blob/e47b18511a824cb292b7411eefabdd44fb883c90/appattest-circuits/program/src/attestation.rs))
   - <https://devfolio.co/projects/drinkz-e073> ([archived copy](https://web.archive.org/web/20261217012630/https://devfolio.co/projects/drinkz-e073))
   - <https://github.com/a00012025/zk-app-attest/blob/bf2f288c54ca0ef825f5ba47888ea0bfdc26b094/zk_attest/methods/guest/src/main.rs> ([archived copy](https://web.archive.org/web/20261217014505/https://github.com/a00012025/zk-app-attest/blob/bf2f288c54ca0ef825f5ba47888ea0bfdc26b094/zk_attest/methods/guest/src/main.rs))
   - <https://github.com/ElusAegis/MobiScale/blob/0af9e58fc81cec0cc17c8f4b5b95a7b66045858d/risc0-circuit/guest/src/bin/attestation.rs> ([archived copy](https://web.archive.org/web/20261217013117/https://github.com/ElusAegis/MobiScale/blob/0af9e58fc81cec0cc17c8f4b5b95a7b66045858d/risc0-circuit/guest/src/bin/attestation.rs))
   - <https://github.com/zkmopro/mopro/blob/8aeb8baef2a5b70c9b985b64d29c05b6f399b116/docs/blog/2025-07-29-ethglobal-cannes-2025.md> ([archived copy](https://web.archive.org/web/20261217015925/https://github.com/zkmopro/mopro/blob/8aeb8baef2a5b70c9b985b64d29c05b6f399b116/docs/blog/2025-07-29-ethglobal-cannes-2025.md))
   - <https://ethglobal.com/showcase/testament-79f0t> ([archived copy](https://web.archive.org/web/20261217013043/https://ethglobal.com/showcase/testament-79f0t))
   - <https://ethglobal.com/events/trifecta> ([archived copy](https://web.archive.org/web/20261217012129/https://ethglobal.com/events/trifecta))

16. "At WWDC in June, Apple announced that in iOS 27, App Attest’s attestation and every signed request carry a hash of the running app’s code."  
   Apple's WWDC26 session 201 names two new iOS 27 extensions in the authenticator data, the launch validation category and the bundle version; its transcript does not mention a code hash. The code hash is turned on by the entitlement com.apple.developer.devicecheck.app-attest-opt-in = CDhash. Its effect is documented in our repository's evidence page and build rule, from captures on an iPhone and a Mac: on iOS 18.5 the CDHash was reported outside the data Apple signs, while in the iOS 27.2 beta it is inside, in the attestation and in each assertion. Darkbloom's release script sets the same entitlement. A provisioning profile pasted in Apple Developer Forums thread 804117, dated "Oct '25", already contains the entitlement; the forum refuses automated fetches, so the thread is not text-checked here.
   - <https://developer.apple.com/videos/play/wwdc2026/201/> ([archived copy](https://web.archive.org/web/20261217012555/https://developer.apple.com/videos/play/wwdc2026/201/))
   - <https://github.com/safehivemind/app-attest-onchain/blob/87077744602b896e899b3944df3f6695abd41985/docs/build-rule.md> ([archived copy](https://web.archive.org/web/20261217015246/https://github.com/safehivemind/app-attest-onchain/blob/87077744602b896e899b3944df3f6695abd41985/docs/build-rule.md))
   - <https://github.com/Layr-Labs/d-inference/blob/57df1f8f4d50bccbc36ad3d068795f4d3ba86ca6/scripts/prepare-app-attest-entitlements.py> ([archived copy](https://web.archive.org/web/20261217013527/https://github.com/Layr-Labs/d-inference/blob/57df1f8f4d50bccbc36ad3d068795f4d3ba86ca6/scripts/prepare-app-attest-entitlements.py))
   - <https://developer.apple.com/forums/thread/804117> ([archived copy](https://web.archive.org/web/20261217012523/https://developer.apple.com/forums/thread/804117))
   - <https://github.com/safehivemind/app-attest-onchain/blob/de9f8b373c6323e6da162f4195084137dcaf5d38/docs/evidence.md> ([archived copy](https://web.archive.org/web/20261217163029/https://github.com/safehivemind/app-attest-onchain/blob/de9f8b373c6323e6da162f4195084137dcaf5d38/docs/evidence.md))

17. "is supported on all Apple platforms"  
   WWDC26 session 201, "Secure your apps with App Attest", contains the quoted sentence. Apple's API listing for DCAppAttestService gives macOS 11.0 as the API's introduction version; Darkbloom's paper as updated on 24 March 2026 says isSupported returns false on macOS, before macOS 27 shipped.
   - <https://developer.apple.com/videos/play/wwdc2026/201/> ([archived copy](https://web.archive.org/web/20261217012555/https://developer.apple.com/videos/play/wwdc2026/201/))
   - <https://developer.apple.com/documentation/devicecheck/dcappattestservice> ([archived copy](https://web.archive.org/web/20261217010744/https://developer.apple.com/documentation/devicecheck/dcappattestservice))
   - <https://github.com/Layr-Labs/d-inference/blob/e1784302ca3d5a8e7093bf18ddb96c78c4a44623/papers/dginf-private-inference.tex> ([archived copy](https://web.archive.org/web/20261217013948/https://github.com/Layr-Labs/d-inference/blob/e1784302ca3d5a8e7093bf18ddb96c78c4a44623/papers/dginf-private-inference.tex))

18. "macOS 27 shipped on 14 September with the same code hash as iOS 27."  
   MacRumors reported on 14 September 2026 that Apple released macOS Golden Gate 27 that day. Our repository's build rule describes the same CDHash extension in captures from an iPhone and a Mac.
   - <https://www.macrumors.com/2026/09/14/apple-releases-macos-golden-gate/> ([archived copy](https://web.archive.org/web/20261217021138/https://www.macrumors.com/2026/09/14/apple-releases-macos-golden-gate/))
   - <https://github.com/safehivemind/app-attest-onchain/blob/87077744602b896e899b3944df3f6695abd41985/docs/build-rule.md> ([archived copy](https://web.archive.org/web/20261217015246/https://github.com/safehivemind/app-attest-onchain/blob/87077744602b896e899b3944df3f6695abd41985/docs/build-rule.md))

19. "is the first high-profile use of App Attest on a Mac based on this principle."  
   d-inference, the source of Darkbloom, is in the Layr-Labs GitHub organization. It added an App Attest shadow archive on 14 September 2026 (commit 2232503f, provider 0.9.3) and allowed App Attest-qualified providers without Darkbloom's MDM on 18 September (d78ae77e). That it is the first high-profile use on a Mac is the author's assessment: the API was unavailable on macOS before macOS 27, and no earlier macOS deployment was found.
   - <https://github.com/Layr-Labs/d-inference/commit/2232503f85c044d62afcc4c30cb21fca0564f9ce> ([archived copy](https://web.archive.org/web/20261217014137/https://github.com/Layr-Labs/d-inference/commit/2232503f85c044d62afcc4c30cb21fca0564f9ce))
   - <https://github.com/Layr-Labs/d-inference/commit/d78ae77efaad100ad59d7ea35487a09085f04889> ([archived copy](https://web.archive.org/web/20261217014247/https://github.com/Layr-Labs/d-inference/commit/d78ae77efaad100ad59d7ea35487a09085f04889))

20. "Anyone with a Mac can join and use its spare cycles to serve other people’s requests"  
   Darkbloom's README (then DGInf) said in March 2026 that Mac owners rent out idle compute.
   - <https://github.com/Layr-Labs/d-inference/blob/1fe2a0e01df98ae638e7334a565014c3e516f48e/README.md> ([archived copy](https://web.archive.org/web/20261217013250/https://github.com/Layr-Labs/d-inference/blob/1fe2a0e01df98ae638e7334a565014c3e516f48e/README.md))

21. "does not pass them on to clients."  
   Darkbloom's provider attestation documentation says public proof views omit raw certificates and receipt blobs. The public endpoint GET /v1/providers/attestation, captured on 16 December 2026, lists 1,023 providers (955 with app_attest_authorized true) with verdicts and posture flags and no certificate chain, assertion or CDHash.
   - <https://github.com/Layr-Labs/d-inference/blob/57df1f8f4d50bccbc36ad3d068795f4d3ba86ca6/docs/provider/attestation.md> ([archived copy](https://web.archive.org/web/20261217013450/https://github.com/Layr-Labs/d-inference/blob/57df1f8f4d50bccbc36ad3d068795f4d3ba86ca6/docs/provider/attestation.md))
   - <https://api.darkbloom.dev/v1/providers/attestation> ([archived copy](https://web.archive.org/web/20261217011905/https://api.darkbloom.dev/v1/providers/attestation))
   - Data: [`darkbloom/providers-attestation-2026-12-16.json`](darkbloom/providers-attestation-2026-12-16.json)

22. "end-to-end encrypted inference offered by private inference services like Venice, NEAR AI, and Phala."  
   Venice's documentation says E2EE prompts are encrypted on the client and only the TEE can decrypt them. NEAR AI documents end-to-end encrypted chat completions. Phala's documentation says its E2EE encrypts fields between the client and the attested gateway and that decryption happens inside that gateway, so at Phala the request is opened by a gateway the client has attested, not by the model machine.
   - <https://docs.venice.ai/guides/features/tee-e2ee-models> ([archived copy](https://web.archive.org/web/20261217012126/https://docs.venice.ai/guides/features/tee-e2ee-models))
   - <https://docs.near.ai/cloud/guides/e2ee-chat-completions> ([archived copy](https://web.archive.org/web/20261217012838/https://docs.near.ai/cloud/guides/e2ee-chat-completions))
   - <https://docs.phala.com/phala-cloud/confidential-ai/confidential-model/e2ee-encryption> ([archived copy](https://web.archive.org/web/20261217012916/https://docs.phala.com/phala-cloud/confidential-ai/confidential-model/e2ee-encryption))

23. "It is an instance of the attestation standard at ERC733.org."  
   ERC733.org presents ERC-733, a proposed standard for TEE-EVM co-processing by Justin Zhang and Andrew Miller. Our repository's erc733.md places the check-in app in it.
   - <https://erc733.org/> ([archived copy](https://web.archive.org/web/20261217012023/https://www.erc733.org/))
   - <https://github.com/safehivemind/app-attest-onchain/blob/87077744602b896e899b3944df3f6695abd41985/docs/erc733.md> ([archived copy](https://web.archive.org/web/20261217015333/https://github.com/safehivemind/app-attest-onchain/blob/87077744602b896e899b3944df3f6695abd41985/docs/erc733.md))

24. "Using App Attest requires a paid Apple developer account ($99 per year)"  
   Apple's developer program page lists a $99 annual membership.
   - <https://developer.apple.com/programs/> ([archived copy](https://web.archive.org/web/20261217162946/https://developer.apple.com/programs/))

25. "a table with one hash for each 16 KiB page of the executable"  
   Our repository's evidence page follows one capture through each structure: the CDHash is the SHA-256 of the CodeDirectory, whose page size field is 14 (16,384-byte pages). The build rule lists what registerBuild compares: every code-page hash after page zero and the code limit, page zero with three size fields masked, and bundle-file templates.
   - <https://github.com/safehivemind/app-attest-onchain/blob/87077744602b896e899b3944df3f6695abd41985/docs/build-rule.md> ([archived copy](https://web.archive.org/web/20261217015246/https://github.com/safehivemind/app-attest-onchain/blob/87077744602b896e899b3944df3f6695abd41985/docs/build-rule.md))
   - <https://github.com/safehivemind/app-attest-onchain/blob/de9f8b373c6323e6da162f4195084137dcaf5d38/docs/evidence.md> ([archived copy](https://web.archive.org/web/20261217163029/https://github.com/safehivemind/app-attest-onchain/blob/de9f8b373c6323e6da162f4195084137dcaf5d38/docs/evidence.md))

26. "from 14.5M gas down to about 4.5M"  
   On Base Sepolia, enrollLeafProof used 4,507,317 gas (issue #4) and the Solidity enroll of the earlier deployment used 14,520,888 (issue #2), per the receipts in onchain/. Base's precompile list includes P256VERIFY at 0x…0100, introduced in Fjord; AppleAttest.sol calls that address.
   - <https://base-sepolia.blockscout.com/tx/0x7f392a5240a4dc7ccf1fee6ec9b4706ef7268977e527c4ff240f35b571a0572a> ([archived copy](https://web.archive.org/web/20261217163750/https://base-sepolia.blockscout.com/tx/0x7f392a5240a4dc7ccf1fee6ec9b4706ef7268977e527c4ff240f35b571a0572a))
   - <https://base-sepolia.blockscout.com/tx/0xdb244ca143cd7b85955e97c0210984b11cb605a99283e2fe0c1bc17e486389ce> ([archived copy](https://web.archive.org/web/20261217163828/https://base-sepolia.blockscout.com/tx/0xdb244ca143cd7b85955e97c0210984b11cb605a99283e2fe0c1bc17e486389ce))
   - <https://github.com/safehivemind/app-attest-onchain/issues/2> ([archived copy](https://web.archive.org/web/20261217015533/https://github.com/safehivemind/app-attest-onchain/issues/2))
   - <https://github.com/safehivemind/app-attest-onchain/blob/87077744602b896e899b3944df3f6695abd41985/circuit/README.md> ([archived copy](https://web.archive.org/web/20261217015006/https://github.com/safehivemind/app-attest-onchain/blob/87077744602b896e899b3944df3f6695abd41985/circuit/README.md))
   - <https://docs.base.org/specifications/base-protocol/execution/precompiles> ([archived copy](https://web.archive.org/web/20261217012805/https://docs.base.org/specifications/base-protocol/execution/precompiles))
   - <https://github.com/safehivemind/app-attest-onchain/blob/87077744602b896e899b3944df3f6695abd41985/contracts/src/attest/AppleAttest.sol> ([archived copy](https://web.archive.org/web/20261217015212/https://github.com/safehivemind/app-attest-onchain/blob/87077744602b896e899b3944df3f6695abd41985/contracts/src/attest/AppleAttest.sol))
   - Data: [`onchain/`](onchain/)

27. "anyone can register their own signed copy of one."  
   The README says registerBuild admits any copy with the same code pages, masked page zero, execution-relevant CodeDirectory header and entitlements, with Info.plist and the resource seal equal to the approved ones except for the signer's bundle ID and profile hash. CDRegistry.sol implements it.
   - <https://github.com/safehivemind/app-attest-onchain/blob/fab997a24dc10361101687a82aa9fcd7d6cf495b/README.md> ([archived copy](https://web.archive.org/web/20261217163102/https://github.com/safehivemind/app-attest-onchain/blob/fab997a24dc10361101687a82aa9fcd7d6cf495b/README.md))
   - <https://github.com/safehivemind/app-attest-onchain/blob/fab997a24dc10361101687a82aa9fcd7d6cf495b/contracts/src/CDRegistry.sol> (archive failed: HTTP Error 404: NOT FOUND)

28. "Each message is hashed together with the chain ID and the contract's address"  
   MacCheckIn.sol hashes each check-in with block.chainid and address(this); App.swift builds the same message.
   - <https://github.com/safehivemind/app-attest-onchain/blob/87077744602b896e899b3944df3f6695abd41985/App.swift> ([archived copy](https://web.archive.org/web/20261217014857/https://github.com/safehivemind/app-attest-onchain/blob/87077744602b896e899b3944df3f6695abd41985/App.swift))
   - <https://github.com/safehivemind/app-attest-onchain/blob/87077744602b896e899b3944df3f6695abd41985/contracts/src/MacCheckIn.sol> ([archived copy](https://web.archive.org/web/20261217015138/https://github.com/safehivemind/app-attest-onchain/blob/87077744602b896e899b3944df3f6695abd41985/contracts/src/MacCheckIn.sol))

29. "compile the app with Xcode 27.2 and run compare.py against the release"  
   The README says rebuilding needs Xcode 27.2 and that two clean builds matched the notarized release under compare.py. compile.sh, compare.py and tools/cd_args.py are in the repository at the pinned commit.
   - <https://github.com/safehivemind/app-attest-onchain/blob/87077744602b896e899b3944df3f6695abd41985/README.md> ([archived copy](https://web.archive.org/web/20261217014931/https://github.com/safehivemind/app-attest-onchain/blob/87077744602b896e899b3944df3f6695abd41985/README.md))
   - <https://github.com/safehivemind/app-attest-onchain/blob/87077744602b896e899b3944df3f6695abd41985/docs/erc733.md> ([archived copy](https://web.archive.org/web/20261217015333/https://github.com/safehivemind/app-attest-onchain/blob/87077744602b896e899b3944df3f6695abd41985/docs/erc733.md))
   - <https://github.com/safehivemind/app-attest-onchain/blob/87077744602b896e899b3944df3f6695abd41985/compile.sh> ([archived copy](https://web.archive.org/web/20261217015112/https://github.com/safehivemind/app-attest-onchain/blob/87077744602b896e899b3944df3f6695abd41985/compile.sh))
   - <https://github.com/safehivemind/app-attest-onchain/blob/87077744602b896e899b3944df3f6695abd41985/compare.py> ([archived copy](https://web.archive.org/web/20261217015040/https://github.com/safehivemind/app-attest-onchain/blob/87077744602b896e899b3944df3f6695abd41985/compare.py))
   - <https://github.com/safehivemind/app-attest-onchain/blob/87077744602b896e899b3944df3f6695abd41985/tools/cd_args.py> ([archived copy](https://web.archive.org/web/20261217015407/https://github.com/safehivemind/app-attest-onchain/blob/87077744602b896e899b3944df3f6695abd41985/tools/cd_args.py))

30. "Naming an address, then or in a later check-in, claims it as a non-transferable token, one per chip."  
   MacCheckIn.sol keeps a list of Apple chips, each with at most one non-transferable token, and its tokenURI draws the image in the contract from the chip name, device hash and graffiti.
   - <https://github.com/safehivemind/app-attest-onchain/blob/fab997a24dc10361101687a82aa9fcd7d6cf495b/contracts/src/MacCheckIn.sol> ([archived copy](https://web.archive.org/web/20261217163211/https://github.com/safehivemind/app-attest-onchain/blob/fab997a24dc10361101687a82aa9fcd7d6cf495b/contracts/src/MacCheckIn.sol))

31. "Our Mac mini's token"  
   The token was minted on 17 December 2026 by the check-in in issue #9 from our Mac mini (transaction 0x05b1770f…), with the graffiti "checked in from a Mac mini", which the token's on-chain metadata carries. Blockscout shows the token on the MacCheckIn contract 0x8dCb8bCde1363707a6299b918210527128Dd8326 on Base Sepolia.
   - <https://github.com/safehivemind/app-attest-onchain/issues/9> ([archived copy](https://web.archive.org/web/20261217163246/https://github.com/safehivemind/app-attest-onchain/issues/9))
   - <https://base-sepolia.blockscout.com/tx/0x05b1770f3b7743e888e147793f2b945e8136c5324739d139596e9a9886e7c3dc> ([archived copy](https://web.archive.org/web/20261217163710/https://base-sepolia.blockscout.com/tx/0x05b1770f3b7743e888e147793f2b945e8136c5324739d139596e9a9886e7c3dc))
   - <https://base-sepolia.blockscout.com/token/0x8dCb8bCde1363707a6299b918210527128Dd8326/instance/106259012100935842946546532183369599765921326939070980908063425725586554661473> ([archived copy](https://web.archive.org/web/20261217162913/https://base-sepolia.blockscout.com/token/0x8dCb8bCde1363707a6299b918210527128Dd8326/instance/106259012100935842946546532183369599765921326939070980908063425725586554661473))

32. "Much of a hardware TEE is implemented in microcode and firmware"  
   Much of TDX is implemented in the TDX module, which is software that runs in the CPU's SEAM mode; Intel publishes its source, and its measurement appears in a TDX quote as mr_seam.
   - <https://github.com/intel/confidential-computing.tdx.tdx-module/tree/a7b07e617f069ea34103cedd3259cec167fa5bd8> ([archived copy](https://web.archive.org/web/20261217014721/https://github.com/intel/confidential-computing.tdx.tdx-module/tree/a7b07e617f069ea34103cedd3259cec167fa5bd8))

33. "TDX and SEV-SNP encrypt memory, but with static encryption, which gives little defense against an interposer"  
   Battering RAM (IEEE S&P 2026) is a low-cost interposer attack on confidential computing. WireTap shows a DDR4 interposer recovering an SGX attestation key, using the deterministic memory encryption of Intel's scalable SGX.
   - <https://batteringram.eu/> ([archived copy](https://web.archive.org/web/20261117174637/https://batteringram.eu/))
   - <https://wiretap.fail/> ([archived copy](https://web.archive.org/web/20261121081400/https://wiretap.fail/))

34. "Apple documents no such feature"  
   Apple's Platform Security guide describes the Memory Protection Engine, which encrypts the Secure Enclave's own region of DRAM; the guide pages read describe no encryption of application memory.
   - <https://support.apple.com/guide/security/secure-enclave-sec59b0b31ff/web> ([archived copy](https://web.archive.org/web/20261217020922/https://support.apple.com/guide/security/the-secure-enclave-sec59b0b31ff/web))

35. "On iPhones before the iPhone 18 Pro, the DRAM is a separate package soldered directly on top of the processor"  
   Apple does not document the iPhone's memory packaging. TechInsights' teardowns report package-on-package assemblies, with the DRAM on top of the processor, in the iPhone 13 Pro (A15) and the iPhone 7 (A10). TechInsights' A20 Pro page says the iPhone 18 Pro brings "advanced memory packaging"; it does not describe the new arrangement.
   - <https://www.techinsights.com/blog/teardown/apple-iphone-13-pro-teardown> ([archived copy](https://web.archive.org/web/20261217163520/https://www.techinsights.com/blog/teardown/apple-iphone-13-pro-teardown))
   - <https://www.techinsights.com/blog/apple-iphone-7-teardown> ([archived copy](https://web.archive.org/web/20261217021953/https://www.techinsights.com/blog/apple-iphone-7-teardown))
   - <https://techinsights.com/ja/node/61924> ([archived copy](https://web.archive.org/web/20261217163355/https://techinsights.com/ja/node/61924))

36. "On an M-series Mac, the DRAM chips sit beside the processor inside a single package"  
   Apple's M1 announcement says the unified memory sits in a single pool within a custom package. iFixit's M1 MacBook teardown shows the RAM baked into the M1 package.
   - <https://www.apple.com/newsroom/2020/11/apple-unleashes-m1/> ([archived copy](https://web.archive.org/web/20261217021103/https://www.apple.com/newsroom/2020/11/apple-unleashes-m1/))
   - <https://www.ifixit.com/News/46884/m1-macbook-teardowns-something-old-something-new> ([archived copy](https://web.archive.org/web/20261217163434/https://www.ifixit.com/News/46884/m1-macbook-teardowns-something-old-something-new))

37. "Notarization is automated and returns almost immediately"  
   Apple's documentation describes the notary service as an automated system that scans Developer ID-signed software for malicious components, and says the scan "usually takes less than an hour". macOS requires notarization for software distributed with Developer ID since macOS 10.15.
   - <https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution> ([archived copy](https://web.archive.org/web/20261217012446/https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution))

38. "Mac Minis overbought in the OpenClaw frenzy of early 2026"  
   The photo and the follow-up are the two X posts linked in the caption, of 25 January 2026 and eleven weeks later. X refuses automated fetches, so they are not text-checked here.
   - <https://x.com/mikecantmiss/status/2015450752378908835> (archive failed: HTTP Error 523: UNKNOWN)
   - <https://x.com/mikecantmiss/status/2042972882364453321> (archive failed: HTTP Error 523: UNKNOWN)

39. "already runs a P2P network in devproof mode"  
   Zecky's design note says Go Max, the node in Lock it for Mac, is open source and reachable over Tor, so anyone could run a changed copy that, among other things, "logs which wallets ask about what". A node answers with App Attest statements, and with the CDHash opt-in (build 9 on) the statement names the exact code, which a peer checks against a rebuild of the published source. The note marks the feature experimental and off by default.
   - <https://github.com/zecky-app/zecky-lock-it-mac/blob/4e2e7d4289ad4dbeb75e8b4293be66e5ad22e32b/docs/ATTESTED_STATEMENTS.md> ([archived copy](https://web.archive.org/web/20261217015851/https://github.com/zecky-app/zecky-lock-it-mac/blob/4e2e7d4289ad4dbeb75e8b4293be66e5ad22e32b/docs/ATTESTED_STATEMENTS.md))

40. "Nobody in the chain can see your prompts"  
   The README at d-inference 1fe2a0e (23 March 2026, under the name DGInf) says nobody in the chain can see prompts, naming the coordinator, the provider and DGInf. The README at ce809b7 (21 September 2026) replaces those sentences with a description of hop-by-hop encryption in which the coordinator opens each request.
   - <https://github.com/Layr-Labs/d-inference/blob/1fe2a0e01df98ae638e7334a565014c3e516f48e/README.md> ([archived copy](https://web.archive.org/web/20261217013250/https://github.com/Layr-Labs/d-inference/blob/1fe2a0e01df98ae638e7334a565014c3e516f48e/README.md))
   - <https://github.com/Layr-Labs/d-inference/blob/ce809b7921e7d9ce7962b0426b00af5d22ed55ff/README.md> ([archived copy](https://web.archive.org/web/20261217013910/https://github.com/Layr-Labs/d-inference/blob/ce809b7921e7d9ce7962b0426b00af5d22ed55ff/README.md))
   - <https://github.com/Layr-Labs/d-inference/blob/57df1f8f4d50bccbc36ad3d068795f4d3ba86ca6/docs/architecture/security/encryption.md> ([archived copy](https://web.archive.org/web/20261217013352/https://github.com/Layr-Labs/d-inference/blob/57df1f8f4d50bccbc36ad3d068795f4d3ba86ca6/docs/architecture/security/encryption.md))

41. "attempting to use other features like MDA that could not constrain even the developer."  
   Darkbloom's paper describes its earlier attestation layers: a Secure Enclave signature, Apple MDM, Apple's Managed Device Attestation (MDA) and, from June 2026, APNs code-identity attestation. It says APNs binds the App ID and Team ID, not the exact binary version.
   - <https://github.com/Layr-Labs/d-inference/commit/8b39240951da2db3c12e93ae5a9568e41b6e7d21> ([archived copy](https://web.archive.org/web/20261217014212/https://github.com/Layr-Labs/d-inference/commit/8b39240951da2db3c12e93ae5a9568e41b6e7d21))
   - <https://github.com/Layr-Labs/d-inference/commit/ec8b8cac1cdd3ad1e085d242925bf2346b6d0eb6> ([archived copy](https://web.archive.org/web/20261217014321/https://github.com/Layr-Labs/d-inference/commit/ec8b8cac1cdd3ad1e085d242925bf2346b6d0eb6))
   - <https://github.com/Layr-Labs/d-inference/blob/80d7f5656b7a21911e7bc4123a7cfdb5e14c06e7/papers/dginf-private-inference.tex> ([archived copy](https://web.archive.org/web/20261217013600/https://github.com/Layr-Labs/d-inference/blob/80d7f5656b7a21911e7bc4123a7cfdb5e14c06e7/papers/dginf-private-inference.tex))

42. "I earned bug bounties in June and in September"  
   No public source. The September finding is written up in "The five-minute window", not yet published; the June bounty has no write-up.
