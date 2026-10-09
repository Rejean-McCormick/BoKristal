# Couches de sécurité et variantes d'accès

**Champs indépendants :** intégrité, authentification d'éditeur, accès, confidentialité, révocation, confidentialité des métadonnées, confidentialité de la recherche, disponibilité, contrôle d'auteur. Ne jamais présenter « read-only » comme synonyme de cryptage ou de secret.

| Profil | Exemple | Lecture | Confidentialité | Clé de déverrouillage | Dépendance réseau |
|---|---|---|---|---|---|
| **T0 Open** | primaire | libre, artefact immuable | aucune | aucune | aucune |
| **T1 Signed** | livre commercial public | libre ou accès catalogue | aucune si fichiers en clair | clé publique éditeur | aucune à l'usage |
| **T2 Personal Vault** | mémoire de conversation | privé | chiffrement au repos | passphrase forte, KeyStore/Keychain option | aucune après provisioning |
| **T3 Managed** | plans/procédures | ACL + rôles | enveloppes chiffrées, gestion de clés | TPM/TEE/Secure Enclave, SSO, MDM option | selon politique / durée offline |
| **T4 Regulated** | sensible | accès conditionnel audité | cloisonnement, HSM, restauration, logs | KMS institutionnel et contrôles attestés | décidé contractuellement |

Les profils sont un **niveau d'exigence**, pas une garantie de conformité ni certification cryptographique.

## Construction cryptographique recommandée — NON implémentée

1. Clé de contenu par BookPack ou segment (`DEK`) générée aléatoirement par CSPRNG, chiffrement authentifié (AES-256-GCM ou XChaCha20-Poly1305) avec nonces uniques et AAD liée à l'édition/segment.
2. Enveloppe `DEK` avec `KEK` dérivée/encapsulée selon destinataire (passphrase avec Argon2id paramètres calibrés, KMS, ou clé non exportable TPM/TEE/Secure Enclave). Rotation par re-wrap contrôlé si possible.
3. Métadonnées publiques minimales; manifeste privé chiffré également si titres/répertoires révèlent l'entreprise.
4. Signature d'éditeur de l'enveloppe et des digests + trust policy séparée (clé épinglée, rotation, révocation, témoignage de transparence si possible).
5. Mise à jour atomic; effacement de clés en RAM après usage dans la mesure offerte par l'OS; cache et sauvegardes protégés.
6. KMS/IdP pour licences et révocation, avec règle explicite de durée de cache offline et failles résiduelles.

Les signatures Ed25519 du prototype démontrent l'authentification de bytes contre une **clé publique confiée hors bande**; elles ne gèrent ni PKI, ni revocation, ni key rollover, ni HSM.

## Authentification facultative

- **Biométrie :** utiliser Face ID/Touch ID/Android BiometricPrompt pour débloquer une clé système; ne jamais stocker d'empreintes biométriques ou de photos de visage dans le BookPack.
- **PIN/password :** utiliser une dérivation de clé résistante, limites d'essais et récupération; un simple PIN local comme seul secret cryptographique est faible.
- **Device lock :** wrapper la clé sous hardware keystore lorsque présent. Le « hardware ID » brut/MAC/IMEI est mutable/spoofable, non secret et parfois interdit aux applications; n'est pas une clé crypto.
- **Location lock :** signal politique pour déclencher un contrôle en ligne, pas moyen sûr d'empêcher lecture après copie (GPS spoof, absence GPS, privée). Mode hors ligne géofencé = faible garantie.
- **Host / TPM attestation :** attestation sécurisée du code et du périphérique quand matériel/OS supportés, mais aucune preuve parfaite contre extraction après déchiffrement, capture écran ou opérateur privilégié.
- **Boîtier avec serrure :** résistance physique supplémentaire, chiffrement demeure nécessaire pour perte/vol du SSD.

## Read-only concret

Public : pack signé, système de fichiers monté read-only, annots en overlay. Client hostile peut toujours copier les données. Privé : contrôle des écritures de canon + ACL + chiffrement, mais un utilisateur autorisé peut généralement photographier, transcrire ou capturer le contenu; pas de promesse de DRM inviolable.

## Références de sécurité

- Android Keystore / StrongBox : https://developer.android.com/privacy-and-security/keystore
- Apple Secure Enclave et Keychain : https://developer.apple.com/documentation/security/protecting-keys-with-the-secure-enclave
- OWASP MASVS : https://mas.owasp.org/MASVS/
