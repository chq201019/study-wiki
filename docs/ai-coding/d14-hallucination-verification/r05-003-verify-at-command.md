---
title: "AT 指令核验——面向OTA 升级的操作与验收"
description: "核验 AT 指令语法、参数、响应与版本适用性；结合无线 OTA 升级、签名与回滚（ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d14", "幻觉与事实核验", "ota-update", "topic/ota"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF OTA 升级文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 分区表文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Secure Boot v2 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_http_client 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 系统时间文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9110 HTTP 语义 · https://www.rfc-editor.org/rfc/rfc9110.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# AT 指令核验——面向OTA 升级的操作与验收

「AT 指令核验——面向OTA 升级的操作与验收」不假设读者已记住手册细节，因此把对象「无线 OTA 升级、签名与回滚」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D14-new-003）。本页按 AT 指令核验组织：验收命令为 `AT+GMR`，通过标准为「指令有版本/来源」，核验日期 2026-12-16；算例口径种子 4444 示例：帧长 12 B、CRC16=0x7C9C、RSSI -84 dBm、退避 16 s、输入约 564 token/输出约 244 token（示例单价折算 USD 0.000462）。

## 工程锚点表：AT 指令核验——面向OTA…（D14-new-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 无线 OTA 升级、签名与回滚 · 记录 D14-new-003 |
| 主题焦点 | 核验 AT 指令语法、参数、响应与版本适用性；结合无线 OTA 升级、签名与回滚（ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader /… · 记录 D14-new-003 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D14-new-003 |
| 寄存器/环境/约束 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… · 记录 D14-new-003 |
| 主验证命令 | `AT+GMR` · 记录 D14-new-003 |
| 验收指标 | 指令有版本/来源 · 记录 D14-new-003 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D14-new-003 |

## 参数、时序与日志速查：AT 指令核验——面向OTA…（D14-new-003）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D14-new-003） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4444 示例：帧长 12 B、CRC16=0x7C9C、RSSI -84 dBm、退避 16 s、输入约 564 token/输出约 244 token（示例单价折算 USD 0.000462） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D14-new-003 的版本、链接与复查周期 |

## 具体事实（10 项）（D14-new-003）

- **事实 1：** 核对指令是否属于对应固件版本（ESP-AT 版本差异、BLE 指令支持芯片不同）。（D14-new-003）
- **事实 2：** 参数引号/逗号/转义与字节长度必须符合文档，响应成功为 OK/具体前缀。（D14-new-003）
- **事实 3：** AT 指令异步 URC 与响应易混淆，核验时需给完整交互序列。（D14-new-003）
- **事实 4：** 禁止采纳文档中不存在的参数或「万能」指令。（D14-new-003）
- **事实 5：** ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D14-new-003）
- **事实 6：** ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D14-new-003）
- **事实 7：** 启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚。（D14-new-003）
- **事实 8：** esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D14-new-003）
- **事实 9：** 核验 AT 指令语法、参数、响应与版本适用性：本页采用无线 OTA 升级、签名与回滚作为落地对象，示例值均标注条件（D14-new-003）
- **事实 10：** 种子 4444 示例：帧长 12 B、CRC16=0x7C9C、RSSI -84 dBm、退避 16 s、输入约 564 token/输出约 244 token（示例单价折算 USD 0.000462）（D14-new-003）

## 场景拆解与适用边界：AT 指令核验——面向OTA…（D14-new-003）

本页 D14-new-003 的讨论边界限定在无线 OTA 升级、签名与回滚：不做无关 refactor，只围绕 AT 指令核验收集可验证证据，种子 4444 示例：帧长 12 B、CRC16=0x7C9C、RSSI -84 dBm、退避 16 s、输入约 564 token/输出约 244 token（示例单价折算 USD 0.000462）。（记录 S4444-1507/1） 风险前置检查：指令属于其他模组厂商；同时避免固件版本不支持该指令。两项都要写成失败注入或回归用例（补充：见「AT 指令核验——面向OTA 升级的操作与验收」）。（记录 S4444-1507/2）

现场核对项（D14-new-003）：核对指令是否属于对应固件版本（ESP-AT 版本差异、BLE 指令支持芯片不同）。（D14-new-003），同时保留 S4444-1507 的原始输出。记录 D14-new-003 的关键前提：AT 指令异步 URC 与响应易混淆，核验时需给完整交互序列。（D14-new-003）；对应 S4444-1507 的证据文件。对 D14-new-003 而言，ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D14-new-003），这是后续判定与回归的依据（S4444-1507）。

从无线 OTA 升级、签名与回滚的观测点出发，ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D14-new-003）；D14-new-003 的复跑结果记入 S4444-1507。从风险控制角度，esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D14-new-003）；在 D14-new-003 中把它写成失败注入或回归用例（S4444-1507）。本页 D14-new-003 的种子算例（S4444-1507）：帧长 12 B、CRC16=0x7C9C、RSSI -84 dBm、退避 16 s、输入约 564 token/输出约 244 token（USD 0.000462）。

每条结论都对应 ESP-IDF OTA 升级文档的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D14-new-003）（补充：见「AT 指令核验——面向OTA 升级的操作与验收」）。（记录 S4444-1507/3） 本页算例/预算口径：种子 4444 示例：帧长 12 B、CRC16=0x7C9C、RSSI -84 dBm、退避 16 s、输入约 564 token/输出约 244 token（示例单价折算 USD 0.000462）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S4444-1507/4）

对 D14-new-003 的验收而言，种子 4444 示例：帧长 12 B、CRC16=0x7C9C、RSSI -84 dBm、退避 16 s、输入约 564 token/输出约 244 token（示例单价折算 USD 0.000462）（D14-new-003）；核对通过后登记 S4444-1507。在无线 OTA 升级、签名与回滚任务里，esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认；CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE，随后用 D14-new-003/S4444-1507 的记录对照预期。现场记录要点：HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查；填写时附上 D14-new-003 与编号 S4444-1507。编号 S4444-1507（D14-new-003）的算例条件：CRC16=0x7C9C，帧长 12 B，信号 -84 dBm，重试退避 16 s，预算 564+244 token（USD 0.000462）。

D14-new-003 记录的对象为无线 OTA 升级、签名与回滚，主验证命令 `AT+GMR`；本文用 AT 指令核验组织事实、操作与反例，种子 4444 示例：帧长 12 B、CRC16=0x7C9C、RSSI -84 dBm、退避 16 s、输入约 564 token/输出约 244 token（示例单价折算 USD 0.000462）。（记录 S4444-1507/5） 记录 D14-new-003/S4444-1507 的示例参数：12 B 帧、0x7C9C 校验、-84 dBm、16 s 退避、564/244 token（USD 0.000462）。记录 D14-new-003 的下一步：按 `AT+GMR` 复跑并保存输出；若仍失败，把指令属于其他模组厂商写成最小反例。（记录 S4444-1507/6）

具体到 D14-new-003：典型故障现象：写到 99% 重启后仍运行旧版本。结合 AT 指令核验，日志样例：E (4210) esp_https_ota: HTTP client perform failed, code=0xffff；若与预期不符，按 S4444-1507 回到原始证据定位（D14-new-003）。对 D14-new-003 的验收而言，日志样例：I (8200) esp_ota_ops: Written 1024/1024 KB；核对通过后登记 S4444-1507。

## 核心操作要点（8 条）（D14-new-003）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `AT+GMR` 的退出码/摘要，再决定是否修改配置或代码。记录 D14-new-003：对象无线 OTA 升级、签名与回滚，方法 AT 指令核验，验收命令 `AT+GMR`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF OTA 升级文档，噪声日志先裁剪并保留行号。本页输入标识 verify-at-command，来源锚点 ESP-IDF OTA 升级文档，算例/预算种子 4444 示例：帧长 12 B、CRC16=0x7C9C、RSSI -84 dBm、退避 16 s、输入约 564 token/输出约 244 token（示例单价折算 USD 0.000462）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF OTA 升级文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D14-new-003：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `AT+GMR` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D14-new-003：先执行 `AT+GMR` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D14-new-003）：指令有版本/来源；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D14-new-003）：指令属于其他模组厂商；次级风险固件版本不支持该指令。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D14-new-003）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D14-new-003）：下次重跑 `AT+GMR`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D14-new-003）

以下命令按无线 OTA 升级、签名与回滚与 AT 指令核验的路径改写后执行，输出与版本需保存到证据目录（记录 D14-new-003）。

```bash
AT+GMR
AT+CWMODE?
python3 tools/at_trace.py --port /dev/ttyUSB0 --cmd 'AT+CIFSR'
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
# 证据保存与校验：种子 4444 示例：帧长 12 B、CRC16=0x7C9C、RSSI -84 dBm、退避 16 s、输入约 564 token/输出约 244 token（示例单价折算 USD 0.000462）
sha256sum evidence_D14-new-003.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D14-new-003）

```json
{
  "topic": "verify-at-command",
  "domain": "ota-update",
  "steps": [
    "索取 AT 固件版本（AT+GMR）与指令文档链接。",
    "核对指令语法与参数范围。"
  ],
  "checks": [
    "指令有版本/来源",
    "实测交互通过",
    "错误响应符合文档"
  ],
  "source": "ESP-IDF OTA 升级文档",
  "verified_at": "2026-12-16"
}
```

## 记录与判定表（D14-new-003）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「AT 指令核验——面向OTA 升级的操作与验收」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「AT 指令核验——面向OTA 升级的操作与验收」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「AT 指令核验——面向OTA 升级的操作与验收」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「AT 指令核验——面向OTA 升级的操作与验收」核对：指令有版本/来源 | 是否满足「指令有版本/来源」 | 命令 `AT+GMR` 输出/日志 | 通过 / 需复核（D14-new-003） |
| 检查维度 5 | 「AT 指令核验——面向OTA 升级的操作与验收」核对：实测交互通过 | 是否满足「实测交互通过」 | 命令 `AT+GMR` 输出/日志 | 通过 / 需复核（D14-new-003） |

## token/重试预算表（D14-new-003）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 564 token / 输出约 244 token | 按示例单价折算 USD 0.000462；种子 4444 示例：帧长 12 B、CRC16=0x7C9C、RSSI -84 dBm、退避 16 s、输入约 564 token/输出约 244 token（示例单价折算 USD 0.000462） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -84 dBm，帧长 12 B，CRC16=0x7C9C | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D14-new-003 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D14-new-003）

- **误区 1：** 把「指令属于其他模组厂商」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D14-new-003）。纠正：固件版本不支持该指令（记录 D14-new-003）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF OTA 升级文档的适用版本/章节需与无线 OTA 升级、签名与回滚匹配（D14-new-003）。纠正：参数未加引号/转义（记录 D14-new-003）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖固件版本不支持该指令，必须保留失败输出与 diff（D14-new-003）。纠正：把 URC 当响应（记录 D14-new-003）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4444 示例：帧长 12 B、CRC16=0x7C9C、RSSI -84 dBm、退避 16 s、输入约 564 token/输出约 244 token（示例单价折算 USD 0.000462） 仅作口径说明，上板需仪器与环境记录（D14-new-003）。纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D14-new-003）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D14-new-003）。纠正：HTTPS 服务器证书/时间校验失败（记录 D14-new-003）。

## 核对清单（D14-new-003）

- [ ] 指令有版本/来源（D14-new-003）
- [ ] 实测交互通过（D14-new-003）
- [ ] 错误响应符合文档（D14-new-003）
- [ ] 不存在的参数被拒绝（D14-new-003）
- [ ] 从 N-1 升到 N 后重启运行新版本且版本号正确（D14-new-003）
- [ ] 断网/断电注入后设备仍能回滚启动（D14-new-003）
- [ ] 已保存 `AT+GMR` 的原始输出、退出码与版本/日期（2026-12-16）（D14-new-003）
- [ ] 已核对 ESP-IDF OTA 升级文档的适用版本/章节并标注来源（D14-new-003）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D14-new-003）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D14-new-003）

## 关联阅读（D14-new-003）

- 配套深化页：[r05-deepen-003-verify-at-command-team-seat.md](r05-deepen-003-verify-at-command-team-seat.md)
- 同模块关联：[r05-009-verify-formula-unit.md](r05-009-verify-formula-unit.md)
- 跨模块阅读 D17：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D16）：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)
- 跨模块入口（D19）：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)

## 来源与核验日期（D14-new-003）

以下来源用于「AT 指令核验——面向OTA 升级的操作与验收」 口径核对（记录 D14-new-003），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-003）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-003）
- ESP-IDF Secure Boot v2 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-003）
- ESP-IDF esp_http_client 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-003）
- ESP-IDF 系统时间文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-003）
- RFC 9110 HTTP 语义：[https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-003）

---

**上一篇**：[LwIP/TCP 协议栈与 Socket 排错场景下的协议字段核验](./r05-002-verify-protocol-field.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：错误码核验（GNSS/NFC/ESP-NOW）](./r05-004-verify-error-code.md)
