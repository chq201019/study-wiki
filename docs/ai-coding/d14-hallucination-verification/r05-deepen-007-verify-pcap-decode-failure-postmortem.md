---
title: "深化：无线 OTA 升级、签名与回滚场景下的抓包解码核验——失败案例复盘"
description: "失败案例复盘：围绕「无线 OTA 升级、签名与回滚场景下的抓包解码核验」补充无线 OTA 升级、签名与回滚场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d14", "幻觉与事实核验", "ota-update", "topic/ota"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d14-hallucination-verification/r05-007-verify-pcap-decode.md"
sources:
  - "ESP-IDF OTA 升级文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 分区表文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Secure Boot v2 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_http_client 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 系统时间文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9110 HTTP 语义 · https://www.rfc-editor.org/rfc/rfc9110.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 无线 OTA 升级、签名与回滚场景下的抓包解码核验——失败案例复盘

「深化：无线 OTA 升级、签名与回滚场景下的抓包解码核验——失败案例复盘」不假设读者已记住手册细节，因此把对象「无线 OTA 升级、签名与回滚」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D14-deepen-007）。本页按失败案例复盘组织：验收命令为 `tshark -r cap.pcap -Y 'frame.number == 128' -V`，通过标准为「结论引用帧号/字段」，核验日期 2026-12-16；算例口径种子 4845 示例：帧长 53 B、CRC16=0x1ADD、RSSI -45 dBm、退避 1 s、输入约 965 token/输出约 165 token（示例单价折算 USD 0.000487）。

## 事实与参数锚点：深化：无线 OTA 升级、签名与回滚场景…（D14-deepen-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 无线 OTA 升级、签名与回滚 · 记录 D14-deepen-007 |
| 主题焦点 | 失败案例复盘：围绕「无线 OTA 升级、签名与回滚场景下的抓包解码核验」补充无线 OTA 升级、签名与回滚场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D14-deepen-007 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D14-deepen-007 |
| 寄存器/环境/约束 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… · 记录 D14-deepen-007 |
| 主验证命令 | `tshark -r cap.pcap -Y 'frame.number == 128' -V` · 记录 D14-deepen-007 |
| 验收指标 | 结论引用帧号/字段 · 记录 D14-deepen-007 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D14-deepen-007 |

## 关键字段与命令速查表：深化：无线 OTA 升级、签名与回滚场景下的…（D14-deepen-007）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D14-deepen-007） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4845 示例：帧长 53 B、CRC16=0x1ADD、RSSI -45 dBm、退避 1 s、输入约 965 token/输出约 165 token（示例单价折算 USD 0.000487） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D14-deepen-007 的版本、链接与复查周期 |

## 具体事实（10 项）（D14-deepen-007）

- **事实 1：** 结论必须引用具体帧号/流号/字段值，并可由 tshark 命令复现。（D14-deepen-007）
- **事实 2：** 区分真重传、快速重传、乱序与重复，检查 tcp.analysis 标志与序列号。（D14-deepen-007）
- **事实 3：** TLS 加密载荷不可声称看到明文，只可说明 SNI/证书/长度/时序。（D14-deepen-007）
- **事实 4：** 时间偏差/丢包/截断需说明，避免把抓包缺失当协议错误。（D14-deepen-007）
- **事实 5：** ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D14-deepen-007）
- **事实 6：** ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D14-deepen-007）
- **事实 7：** 启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚。（D14-deepen-007）
- **事实 8：** esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D14-deepen-007）
- **事实 9：** 核验模型对抓包现象的解读（重传/乱序/证书/错误码）是否与原始帧一致：本页采用无线 OTA 升级、签名与回滚作为落地对象，示例值均标注条件（D14-deepen-007）
- **事实 10：** 种子 4845 示例：帧长 53 B、CRC16=0x1ADD、RSSI -45 dBm、退避 1 s、输入约 965 token/输出约 165 token（示例单价折算 USD 0.000487）（D14-deepen-007）

## 场景拆解与工程边界：深化：无线 OTA 升级、签名与回滚场景…（D14-deepen-007）

面向无线 OTA 升级、签名与回滚的「深化：无线 OTA 升级、签名与回滚场景下的抓包解码核验——失败案例复盘」（D14-deepen-007）：先列失败案例复盘的输入/输出与判定阈值，再运行 `tshark -r cap.pcap -Y 'frame.number == 128' -V` 对照结果。（记录 S4845-6153/1） 事实依据来自 ESP-IDF OTA 升级文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…。（记录 S4845-6153/2）

记录 D14-deepen-007 的关键前提：ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D14-deepen-007）；对应 S4845-6153 的证据文件。工作底稿里应保留这一条：esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D14-deepen-007）（D14-deepen-007 / S4845-6153）。在 D14-deepen-007 的证据表中补一行：种子 4845 示例：帧长 53 B、CRC16=0x1ADD、RSSI -45 dBm、退避 1 s、输入约 965 token/输出约 165 token（示例单价折算 USD 0.000487）（D14-deepen-007）（编号 S4845-6153）。

从无线 OTA 升级、签名与回滚的观测点出发，ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间；D14-deepen-007 的复跑结果记入 S4845-6153。结合失败案例复盘，HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启；若与预期不符，按 S4845-6153 回到原始证据定位（D14-deepen-007）。编号 S4845-6153（D14-deepen-007）的算例条件：CRC16=0x1ADD，帧长 53 B，信号 -45 dBm，重试退避 1 s，预算 965+165 token（USD 0.000487）。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 ESP-IDF OTA 升级文档的版本与访问日期（补充：见「深化：无线 OTA 升级、签名与回滚场景下的抓包解码核验——失败案例复盘」）。（记录 S4845-6153/3） 记录 D14-deepen-007 的下一步：按 `tshark -r cap.pcap -Y 'frame.number == 128' -V` 复跑并保存输出；若仍失败，把把乱序当重传写成最小反例。（记录 S4845-6153/4）

在 D14-deepen-007 的核查（编号 S4845-6153）中，典型故障现象：OTA 返回 HTTP 404/证书错误。执行失败案例复盘时注意：典型故障现象：新固件启动崩溃后被回滚；最终由 D14-deepen-007 的清单核验（S4845-6153）。现场记录要点：日志样例：E (5100) esp_https_ota: Server certificate validation failed；填写时附上 D14-deepen-007 与编号 S4845-6153。本页 S4845-6153 复算样例：0x1ADD（CRC16）、53 B 载荷、-45 dBm、1 s、965/165 token、USD 0.000487，记录于 D14-deepen-007。

本页 D14-deepen-007 的讨论边界限定在无线 OTA 升级、签名与回滚：不做无关 refactor，只围绕失败案例复盘收集可验证证据，种子 4845 示例：帧长 53 B、CRC16=0x1ADD、RSSI -45 dBm、退避 1 s、输入约 965 token/输出约 165 token（示例单价折算 USD 0.000487）。（记录 S4845-6153/5） 本页 D14-deepen-007 的种子算例（S4845-6153）：帧长 53 B、CRC16=0x1ADD、RSSI -45 dBm、退避 1 s、输入约 965 token/输出约 165 token（USD 0.000487）。本页 D14-deepen-007 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S4845-6153/6）

工作底稿里应保留这一条：让模型列出引用的帧号与字段（D14-deepen-007 / S4845-6153）。在无线 OTA 升级、签名与回滚任务里，结论必须引用具体帧号/流号/字段值，并可由 tshark 命令复现。（D14-deepen-007），随后用 D14-deepen-007/S4845-6153 的记录对照预期。本页证据要求写明：TLS 加密载荷不可声称看到明文，只可说明 SNI/证书/长度/时序。（D14-deepen-007），并据此记录 S4845-6153。

## 核心操作要点（8 条）（D14-deepen-007）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `tshark -r cap.pcap -Y 'frame.number == 128' -V` 的退出码/摘要，再决定是否修改配置或代码。记录 D14-deepen-007：对象无线 OTA 升级、签名与回滚，方法失败案例复盘，验收命令 `tshark -r cap.pcap -Y 'frame.number == 128' -V`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF OTA 升级文档，噪声日志先裁剪并保留行号。本页输入标识 verify-pcap-decode-failure-postmortem，来源锚点 ESP-IDF OTA 升级文档，算例/预算种子 4845 示例：帧长 53 B、CRC16=0x1ADD、RSSI -45 dBm、退避 1 s、输入约 965 token/输出约 165 token（示例单价折算 USD 0.000487）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF OTA 升级文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D14-deepen-007：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D14-deepen-007：先执行 `tshark -r cap.pcap -Y 'frame.number == 128' -V` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D14-deepen-007）：结论引用帧号/字段；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D14-deepen-007）：把乱序当重传；次级风险声称解密 TLS 明文。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D14-deepen-007）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `tshark -r cap.pcap -Y 'frame.number == 128' -V` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D14-deepen-007）：下次重跑 `tshark -r cap.pcap -Y 'frame.number == 128' -V`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D14-deepen-007）

以下命令按无线 OTA 升级、签名与回滚与失败案例复盘的路径改写后执行，输出与版本需保存到证据目录（记录 D14-deepen-007）（补充：见「深化：无线 OTA 升级、签名与回滚场景下的抓包解码核验——失败案例复盘」）。

```bash
tshark -r cap.pcap -Y 'frame.number == 128' -V
tshark -r cap.pcap -Y 'tcp.analysis.retransmission' -T fields -e frame.number -e tcp.seq -e tcp.len
capinfos cap.pcap
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
# 证据保存与校验：种子 4845 示例：帧长 53 B、CRC16=0x1ADD、RSSI -45 dBm、退避 1 s、输入约 965 token/输出约 165 token（示例单价折算 USD 0.000487）
sha256sum evidence_D14-deepen-007.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D14-deepen-007）

```json
{
  "topic": "verify-pcap-decode",
  "domain": "ota-update",
  "steps": [
    "让模型列出引用的帧号与字段。",
    "用 tshark 原命令复跑核对。"
  ],
  "checks": [
    "结论引用帧号/字段",
    "tshark 可复现",
    "加密边界说明清楚"
  ],
  "source": "ESP-IDF OTA 升级文档",
  "verified_at": "2026-12-16"
}
```

## 核对、判定与证据矩阵（D14-deepen-007）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：无线 OTA 升级、签名与回滚场景下的抓包解码…」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「深化：无线 OTA 升级、签名与回滚场景下的抓包解码…」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「深化：无线 OTA 升级、签名与回滚场景下的抓包解码…」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「深化：无线 OTA 升级、签名与回滚场景下的抓包解码…」核对：结论引用帧号/字段 | 是否满足「结论引用帧号/字段」 | 命令 `tshark -r cap.pcap -Y 'frame.number == 128'… | 通过 / 需复核（D14-deepen-007） |
| 检查维度 5 | 「深化：无线 OTA 升级、签名与回滚场景下的抓包解码…」核对：tshark 可复现 | 是否满足「tshark 可复现」 | 命令 `tshark -r cap.pcap -Y 'frame.number == 128'… | 通过 / 需复核（D14-deepen-007） |

## 预算、重试与时间口径（D14-deepen-007）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 965 token / 输出约 165 token | 按示例单价折算 USD 0.000487；种子 4845 示例：帧长 53 B、CRC16=0x1ADD、RSSI -45 dBm、退避 1 s、输入约 965 token/输出约 165 token（示例单价折算 USD 0.000487） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -45 dBm，帧长 53 B，CRC16=0x1ADD | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D14-deepen-007 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D14-deepen-007）

- **误区 1：** 把「把乱序当重传」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D14-deepen-007）。纠正：声称解密 TLS 明文（记录 D14-deepen-007）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF OTA 升级文档的适用版本/章节需与无线 OTA 升级、签名与回滚匹配（D14-deepen-007）。纠正：忽略抓包丢包（记录 D14-deepen-007）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖声称解密 TLS 明文，必须保留失败输出与 diff（D14-deepen-007）。纠正：帧号引用错误（记录 D14-deepen-007）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4845 示例：帧长 53 B、CRC16=0x1ADD、RSSI -45 dBm、退避 1 s、输入约 965 token/输出约 165 token（示例单价折算 USD 0.000487） 仅作口径说明，上板需仪器与环境记录（D14-deepen-007）。纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D14-deepen-007）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D14-deepen-007）。纠正：HTTPS 服务器证书/时间校验失败（记录 D14-deepen-007）。

## 签字前检查（D14-deepen-007）

- [ ] 结论引用帧号/字段（D14-deepen-007）
- [ ] tshark 可复现（D14-deepen-007）
- [ ] 加密边界说明清楚（D14-deepen-007）
- [ ] 不确定处标注（D14-deepen-007）
- [ ] 从 N-1 升到 N 后重启运行新版本且版本号正确（D14-deepen-007）
- [ ] 断网/断电注入后设备仍能回滚启动（D14-deepen-007）
- [ ] 已保存 `tshark -r cap.pcap -Y 'frame.number == 128' -V` 的原始输出、退出码与版本/日期（2026-12-16）（D14-deepen-007）
- [ ] 已核对 ESP-IDF OTA 升级文档的适用版本/章节并标注来源（D14-deepen-007）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D14-deepen-007）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D14-deepen-007）

## 关联阅读（D14-deepen-007）

- 基础页：[r05-007-verify-pcap-decode.md](r05-007-verify-pcap-decode.md)
- 同模块关联：[r05-deepen-004-verify-error-code-audit-license.md](r05-deepen-004-verify-error-code-audit-license.md)
- 跨模块阅读 D17：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D16）：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)
- 跨模块入口（D19）：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)

## 来源与口径核对（D14-deepen-007）

以下来源用于「深化：无线 OTA 升级、签名与回滚场景下的抓包解码核验——失败…」 口径核对（记录 D14-deepen-007），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-007）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-007）
- ESP-IDF Secure Boot v2 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-007）
- ESP-IDF esp_http_client 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-007）
- ESP-IDF 系统时间文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-007）
- RFC 9110 HTTP 语义：[https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-007）

---

**上一篇**：[数据手册引用核验：LwIP/TCP 实战——跨工具同任务对照](./r05-deepen-006-verify-datasheet-citation-cross-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[API/函数签名核验——面向GNSS/NFC/ESP-NOW的操作与验收——弱网与并发压测](./r05-deepen-008-verify-api-signature-weaknet-stress.md)
