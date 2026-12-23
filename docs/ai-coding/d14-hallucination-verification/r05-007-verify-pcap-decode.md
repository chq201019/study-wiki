---
title: "无线 OTA 升级、签名与回滚场景下的抓包解码核验"
description: "核验模型对抓包现象的解读（重传/乱序/证书/错误码）是否与原始帧一致；结合无线 OTA 升级、签名与回滚（ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B…（核验日期 2026-12-16）。"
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

# 无线 OTA 升级、签名与回滚场景下的抓包解码核验

「无线 OTA 升级、签名与回滚场景下的抓包解码核验」不假设读者已记住手册细节，因此把对象「无线 OTA 升级、签名与回滚」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D14-new-007）。本页按抓包解码核验组织：验收命令为 `tshark -r cap.pcap -Y 'frame.number == 128' -V`，通过标准为「结论引用帧号/字段」，核验日期 2026-12-16；算例口径种子 4832 示例：帧长 40 B、CRC16=0xECE0、RSSI -87 dBm、退避 4 s、输入约 952 token/输出约 152 token（示例单价折算 USD 0.000468）。

## 事实与参数锚点：无线 OTA 升级、签名与回滚场景下的抓…（D14-new-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 无线 OTA 升级、签名与回滚 · 记录 D14-new-007 |
| 主题焦点 | 核验模型对抓包现象的解读（重传/乱序/证书/错误码）是否与原始帧一致；结合无线 OTA 升级、签名与回滚（ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义… · 记录 D14-new-007 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D14-new-007 |
| 寄存器/环境/约束 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… · 记录 D14-new-007 |
| 主验证命令 | `tshark -r cap.pcap -Y 'frame.number == 128' -V` · 记录 D14-new-007 |
| 验收指标 | 结论引用帧号/字段 · 记录 D14-new-007 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D14-new-007 |

## 现场速查卡：无线 OTA 升级、签名与回滚场景下的抓包解…（D14-new-007）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D14-new-007） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4832 示例：帧长 40 B、CRC16=0xECE0、RSSI -87 dBm、退避 4 s、输入约 952 token/输出约 152 token（示例单价折算 USD 0.000468） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D14-new-007 的版本、链接与复查周期 |

## 可核验事实（10 条）（D14-new-007）

- **事实 1：** 结论必须引用具体帧号/流号/字段值，并可由 tshark 命令复现。（D14-new-007）
- **事实 2：** 区分真重传、快速重传、乱序与重复，检查 tcp.analysis 标志与序列号。（D14-new-007）
- **事实 3：** TLS 加密载荷不可声称看到明文，只可说明 SNI/证书/长度/时序。（D14-new-007）
- **事实 4：** 时间偏差/丢包/截断需说明，避免把抓包缺失当协议错误。（D14-new-007）
- **事实 5：** ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D14-new-007）
- **事实 6：** ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D14-new-007）
- **事实 7：** 启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚。（D14-new-007）
- **事实 8：** esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D14-new-007）
- **事实 9：** 核验模型对抓包现象的解读（重传/乱序/证书/错误码）是否与原始帧一致：本页采用无线 OTA 升级、签名与回滚作为落地对象，示例值均标注条件（D14-new-007）
- **事实 10：** 种子 4832 示例：帧长 40 B、CRC16=0xECE0、RSSI -87 dBm、退避 4 s、输入约 952 token/输出约 152 token（示例单价折算 USD 0.000468）（D14-new-007）

## 工程场景与边界条件：无线 OTA 升级、签名与回滚场景下的抓…（D14-new-007）

「无线 OTA 升级、签名与回滚场景下的抓包解码核验」是 D14-new-007 的核心记录：对象无线 OTA 升级、签名与回滚，方法抓包解码核验，所有数值均标注来源/测试条件，种子 4832 示例：帧长 40 B、CRC16=0xECE0、RSSI -87 dBm、退避 4 s、输入约 952 token/输出约 152 token（示例单价折算 USD 0.000468）。（记录 S4832-9307/1） 风险前置检查：把乱序当重传；同时避免声称解密 TLS 明文。两项都要写成失败注入或回归用例（补充：见「无线 OTA 升级、签名与回滚场景下的抓包解码核验」）。（记录 S4832-9307/2）

现场核对项（D14-new-007）：典型故障现象：OTA 返回 HTTP 404/证书错误，同时保留 S4832-9307 的原始输出。现场核对项（D14-new-007）：典型故障现象：新固件启动崩溃后被回滚，同时保留 S4832-9307 的原始输出。在 D14-new-007 的证据表中补一行：日志样例：E (5100) esp_https_ota: Server certificate validation failed（编号 S4832-9307）。

在无线 OTA 升级、签名与回滚任务里，日志样例：I (8200) esp_ota_ops: Written 1024/1024 KB，随后用 D14-new-007/S4832-9307 的记录对照预期。结合无线 OTA 升级、签名与回滚的现场条件，用 tshark 原命令复跑核对；在 D14-new-007 中以 `tshark -r cap.pcap -Y 'frame.number == 128' -V` 复验并登记 S4832-9307。本页 S4832-9307 复算样例：0xECE0（CRC16）、40 B 载荷、-87 dBm、4 s、952/152 token、USD 0.000468，记录于 D14-new-007。

验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查（补充：见「无线 OTA 升级、签名与回滚场景下的抓包解码核验」）。（记录 S4832-9307/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S4832-9307/4）

本页证据要求写明：区分真重传、快速重传、乱序与重复，检查 tcp.analysis 标志与序列号。（D14-new-007），并据此记录 S4832-9307。从风险控制角度，时间偏差/丢包/截断需说明，避免把抓包缺失当协议错误。（D14-new-007）；在 D14-new-007 中把它写成失败注入或回归用例（S4832-9307）。复核 D14-new-007 时逐字确认：ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D14-new-007）（S4832-9307）。对 D14-new-007 的预算口径（S4832-9307）：输入 952 token、输出 152 token、折算 USD 0.000468；伴随 0xECE0/40 B/-87 dBm/4 s 的复算参数。

本页 D14-new-007 的讨论边界限定在无线 OTA 升级、签名与回滚：不做无关 refactor，只围绕抓包解码核验收集可验证证据，种子 4832 示例：帧长 40 B、CRC16=0xECE0、RSSI -87 dBm、退避 4 s、输入约 952 token/输出约 152 token（示例单价折算 USD 0.000468）。（记录 S4832-9307/5） 示例值核对行（D14-new-007 / S4832-9307）：40 B、CRC16=0xECE0、-87 dBm、退避 4 s、token 952/152、费用 USD 0.000468。本页 D14-new-007 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S4832-9307/6）

对 D14-new-007 的验收而言，esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D14-new-007）；核对通过后登记 S4832-9307。面向无线 OTA 升级、签名与回滚，种子 4832 示例：帧长 40 B、CRC16=0xECE0、RSSI -87 dBm、退避 4 s、输入约 952 token/输出约 152 token（示例单价折算 USD 0.000468）（D14-new-007）；若偏差超阈值，按 D14-new-007 的步骤回退（S4832-9307）。在 D14-new-007 的核查（编号 S4832-9307）中，esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认；CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE。

## 操作要点（8 条）（D14-new-007）

1. **范围与完成定义。** 「无线 OTA 升级、签名与回滚场景下的抓包解码核验」的第一约束是边界：对象无线 OTA 升级、签名与回滚，方法抓包解码核验，禁止把示例值当实测，任何范围外优化另立任务。记录 D14-new-007：对象无线 OTA 升级、签名与回滚，方法抓包解码核验，验收命令 `tshark -r cap.pcap -Y 'frame.number == 128' -V`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF OTA 升级文档，噪声日志先裁剪并保留行号。本页输入标识 verify-pcap-decode，来源锚点 ESP-IDF OTA 升级文档，算例/预算种子 4832 示例：帧长 40 B、CRC16=0xECE0、RSSI -87 dBm、退避 4 s、输入约 952 token/输出约 152 token（示例单价折算 USD 0.000468）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 4832 示例：帧长 40 B、CRC16=0xECE0、RSSI -87 dBm、退避 4 s、输入约 952 token/输出约 152 token（示例单价折算 USD 0.000468） 仅用于说明计算口径。核验口径 D14-new-007：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D14-new-007：先执行 `tshark -r cap.pcap -Y 'frame.number == 128' -V` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D14-new-007）：结论引用帧号/字段；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D14-new-007）：把乱序当重传；次级风险声称解密 TLS 明文。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 4832 示例：帧长 40 B、CRC16=0xECE0、RSSI -87 dBm、退避 4 s、输入约 952 token/输出约 152 token（示例单价折算 USD 0.000468） 记录。边界记录（D14-new-007）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `tshark -r cap.pcap -Y 'frame.number == 128' -V` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D14-new-007）：下次重跑 `tshark -r cap.pcap -Y 'frame.number == 128' -V`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D14-new-007）

以下命令按无线 OTA 升级、签名与回滚与抓包解码核验的路径改写后执行，输出与版本需保存到证据目录（记录 D14-new-007）。

```bash
tshark -r cap.pcap -Y 'frame.number == 128' -V
tshark -r cap.pcap -Y 'tcp.analysis.retransmission' -T fields -e frame.number -e tcp.seq -e tcp.len
capinfos cap.pcap
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
# 证据保存与校验：种子 4832 示例：帧长 40 B、CRC16=0xECE0、RSSI -87 dBm、退避 4 s、输入约 952 token/输出约 152 token（示例单价折算 USD 0.000468）
sha256sum evidence_D14-new-007.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D14-new-007）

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

## 核对、判定与证据矩阵（D14-new-007）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「无线 OTA 升级、签名与回滚场景下的抓包解码核验」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「无线 OTA 升级、签名与回滚场景下的抓包解码核验」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「无线 OTA 升级、签名与回滚场景下的抓包解码核验」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「无线 OTA 升级、签名与回滚场景下的抓包解码核验」核对：结论引用帧号/字段 | 是否满足「结论引用帧号/字段」 | 命令 `tshark -r cap.pcap -Y 'frame.number == 128'… | 通过 / 需复核（D14-new-007） |
| 检查维度 5 | 「无线 OTA 升级、签名与回滚场景下的抓包解码核验」核对：tshark 可复现 | 是否满足「tshark 可复现」 | 命令 `tshark -r cap.pcap -Y 'frame.number == 128'… | 通过 / 需复核（D14-new-007） |

## 成本与时间口径（D14-new-007）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 952 token / 输出约 152 token | 按示例单价折算 USD 0.000468；种子 4832 示例：帧长 40 B、CRC16=0xECE0、RSSI -87 dBm、退避 4 s、输入约 952 token/输出约 152 token（示例单价折算 USD 0.000468） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -87 dBm，帧长 40 B，CRC16=0xECE0 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D14-new-007 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D14-new-007）

- **误区 1：** 把「把乱序当重传」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D14-new-007）。纠正：声称解密 TLS 明文（记录 D14-new-007）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF OTA 升级文档的适用版本/章节需与无线 OTA 升级、签名与回滚匹配（D14-new-007）。纠正：忽略抓包丢包（记录 D14-new-007）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖声称解密 TLS 明文，必须保留失败输出与 diff（D14-new-007）。纠正：帧号引用错误（记录 D14-new-007）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4832 示例：帧长 40 B、CRC16=0xECE0、RSSI -87 dBm、退避 4 s、输入约 952 token/输出约 152 token（示例单价折算 USD 0.000468） 仅作口径说明，上板需仪器与环境记录（D14-new-007）。纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D14-new-007）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D14-new-007）。纠正：HTTPS 服务器证书/时间校验失败（记录 D14-new-007）。

## 签字前检查（D14-new-007）

- [ ] 结论引用帧号/字段（D14-new-007）
- [ ] tshark 可复现（D14-new-007）
- [ ] 加密边界说明清楚（D14-new-007）
- [ ] 不确定处标注（D14-new-007）
- [ ] 从 N-1 升到 N 后重启运行新版本且版本号正确（D14-new-007）
- [ ] 断网/断电注入后设备仍能回滚启动（D14-new-007）
- [ ] 已保存 `tshark -r cap.pcap -Y 'frame.number == 128' -V` 的原始输出、退出码与版本/日期（2026-12-16）（D14-new-007）
- [ ] 已核对 ESP-IDF OTA 升级文档的适用版本/章节并标注来源（D14-new-007）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D14-new-007）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D14-new-007）

## 关联页面（D14-new-007）

- 配套深化页：[r05-deepen-007-verify-pcap-decode-failure-postmortem.md](r05-deepen-007-verify-pcap-decode-failure-postmortem.md)
- 同模块关联：[r05-010-verify-cross-source.md](r05-010-verify-cross-source.md)
- 跨模块阅读 D17：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D16）：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)
- 跨模块入口（D19）：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)

## 来源与访问日期（D14-new-007）

以下来源用于「无线 OTA 升级、签名与回滚场景下的抓包解码核验」 口径核对（记录 D14-new-007），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-007）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-007）
- ESP-IDF Secure Boot v2 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-007）
- ESP-IDF esp_http_client 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-007）
- ESP-IDF 系统时间文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-007）
- RFC 9110 HTTP 语义：[https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-007）

---

**上一篇**：[数据手册引用核验：LwIP/TCP 实战](./r05-006-verify-datasheet-citation.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[API/函数签名核验——面向GNSS/NFC/ESP-NOW的操作与验收](./r05-008-verify-api-signature.md)
