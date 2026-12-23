---
title: "深化：最小可复现构建：无线 OTA 升级、签名与回滚场景的操作与验收——自动化脚本与批处理"
description: "自动化脚本与批处理：围绕「最小可复现构建：无线 OTA 升级、签名与回滚场景的操作与验收」补充无线 OTA 升级、签名与回滚的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "ota-update", "topic/ota"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-081-min-repro-ota-update.md"
sources:
  - "ESP-IDF OTA 升级文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 分区表文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Secure Boot v2 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_http_client 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 系统时间文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9110 HTTP 语义 · https://www.rfc-editor.org/rfc/rfc9110.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 最小可复现构建：无线 OTA 升级、签名与回滚场景的操作与验收——自动化脚本与批处理

「深化：最小可复现构建：无线 OTA 升级、签名与回滚场景的操作与验收——自动化脚本与批处理」不假设读者已记住手册细节，因此把对象「无线 OTA 升级、签名与回滚」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-081）。本页按最小可复现构建组织：验收命令为 `idf.py partition-table && idf.py partition-table-flash`，通过标准为「列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志（补充：见「深化：最小可复现构建：无线 OTA 升级、签名与回滚场景的操作与验收——自动化脚本与批处理」）。」，核验日期 2026-12-16；算例口径种子 2942 示例：帧长 70 B、CRC16=0x801E、RSSI -67 dBm、退避 4 s、输入约 462 token/输出约 182 token（示例单价折算 USD 0.000357）。

## 对象、参数与验收锚点：深化：最小可复现构建：无线 OTA 升级…（D05-deepen-081）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 无线 OTA 升级、签名与回滚 · 记录 D05-deepen-081 |
| 主题焦点 | 自动化脚本与批处理：围绕「最小可复现构建：无线 OTA 升级、签名与回滚场景的操作与验收」补充无线 OTA 升级、签名与回滚的失败假设复盘、跨工具对照、弱网/并发注入与回归证据 · 记录 D05-deepen-081 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D05-deepen-081 |
| 寄存器/环境/约束 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… · 记录 D05-deepen-081 |
| 主验证命令 | `idf.py partition-table && idf.py partition-table-flash` · 记录 D05-deepen-081 |
| 验收指标 | 列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。· 记录 D05-deepen-081 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D05-deepen-081 |

## 故障现象与参数对照：深化：最小可复现构建：无线 OTA 升级…（D05-deepen-081）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D05-deepen-081） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2942 示例：帧长 70 B、CRC16=0x801E、RSSI -67 dBm、退避 4 s、输入约 462 token/输出约 182 token（示例单价折算 USD 0.000357） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-081 的版本、链接与复查周期 |

## 可核验事实清单（D05-deepen-081）

- **事实 1：** ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D05-deepen-081）
- **事实 2：** ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D05-deepen-081）
- **事实 3：** 启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚。（D05-deepen-081）
- **事实 4：** esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D05-deepen-081）
- **事实 5：** OTA 前应通过 esp_ota_get_next_update_partition 获取非活动分区，并确认分区大小 ≥ 新镜像大小。（D05-deepen-081）
- **事实 6：** 最小复现应同时固定硬件版本、固件 commit、SDK 版本、配置项、网络环境与输入数据五要素。（D05-deepen-081）
- **事实 7：** 把复现步骤压缩成单条可执行命令或脚本，任何人工前置步骤都会降低复现率。（D05-deepen-081）
- **事实 8：** 一次只保留一个变量（信道/SSID/断网时间/负载），去掉与故障无关的业务逻辑。（D05-deepen-081）
- **事实 9：** 记录复现率（如 10 次中 7 次）比「有时出现」更可验收，目标 ≥80%。（D05-deepen-081）
- **事实 10：** 种子 2942 示例：帧长 70 B、CRC16=0x801E、RSSI -67 dBm、退避 4 s、输入约 462 token/输出约 182 token（示例单价折算 USD 0.000357）（D05-deepen-081）

## 适用场景与风险边界：深化：最小可复现构建：无线 OTA 升级…（D05-deepen-081）

面向无线 OTA 升级、签名与回滚的「深化：最小可复现构建：无线 OTA 升级、签名与回滚场景的操作与验收——自动化脚本与批处理」（D05-deepen-081）：先列最小可复现构建的输入/输出与判定阈值，再运行 `idf.py partition-table && idf.py partition-table-flash` 对照结果。（记录 S2942-1839/1） 操作时先读 ESP-IDF OTA 升级文档的版本与章节，再对照本地 `idf.py partition-table && idf.py partition-table-flash` 输出；若结果不符，回到 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED… 检查配置差异。（记录 S2942-1839/2）

把以下内容写入 D05-deepen-081 的复现记录：启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚。（D05-deepen-081）（S2942-1839）。对 D05-deepen-081 而言，OTA 前应通过 esp_ota_get_next_update_partition 获取非活动分区，并确认分区大小 ≥ 新镜像大小。（D05-deepen-081），这是后续判定与回归的依据（S2942-1839）。工作底稿里应保留这一条：把复现步骤压缩成单条可执行命令或脚本，任何人工前置步骤都会降低复现率。（D05-deepen-081）（D05-deepen-081 / S2942-1839）。

执行最小可复现构建时注意：一次只保留一个变量（信道/SSID/断网时间/负载），去掉与故障无关的业务逻辑。（D05-deepen-081）；最终由 D05-deepen-081 的清单核验（S2942-1839）。在无线 OTA 升级、签名与回滚任务里，种子 2942 示例：帧长 70 B、CRC16=0x801E、RSSI -67 dBm、退避 4 s、输入约 462 token/输出约 182 token（示例单价折算 USD 0.000357）（D05-deepen-081），随后用 D05-deepen-081/S2942-1839 的记录对照预期。记录 D05-deepen-081/S2942-1839 的示例参数：70 B 帧、0x801E 校验、-67 dBm、4 s 退避、462/182 token（USD 0.000357）。

事实依据来自 ESP-IDF OTA 升级文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…（补充：见「深化：最小可复现构建：无线 OTA 升级、签名与回滚场景的操作与验收——自动化脚本与批处理」）。（记录 S2942-1839/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S2942-1839/4）

将 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认；CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 列为 D05-deepen-081 的必填证据（编号 S2942-1839）。针对最小可复现构建的落地：HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查；把 D05-deepen-081 的判定结果写入 S2942-1839。本页证据要求写明：典型故障现象：写到 99% 重启后仍运行旧版本，并据此记录 S2942-1839。本页 S2942-1839 复算样例：0x801E（CRC16）、70 B 载荷、-67 dBm、4 s、462/182 token、USD 0.000357，记录于 D05-deepen-081。

把「深化：最小可复现构建：无线 OTA 升级、签名与回滚场景的操作与验收——自动化脚本与批处理」当作一次可复跑的小工程（D05-deepen-081）：对象无线 OTA 升级、签名与回滚，关键约束 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…，并用最小可复现构建固定变量。（记录 S2942-1839/5） 对 D05-deepen-081 的预算口径（S2942-1839）：输入 462 token、输出 182 token、折算 USD 0.000357；伴随 0x801E/70 B/-67 dBm/4 s 的复算参数。记录 D05-deepen-081 的下一步：按 `idf.py partition-table && idf.py partition-table-flash` 复跑并保存输出；若仍失败，把 OTA 分区大小小于新镜像或分区表未更新写成最小反例。（记录 S2942-1839/6）

在 D05-deepen-081 的证据表中补一行：日志样例：E (4210) esp_https_ota: HTTP client perform failed, code=0xffff（编号 S2942-1839）。执行最小可复现构建时注意：日志样例：I (8200) esp_ota_ops: Written 1024/1024 KB；最终由 D05-deepen-081 的清单核验（S2942-1839）。在 D05-deepen-081 的证据表中补一行：HTTPS 服务器证书/时间校验失败（编号 S2942-1839）。

## 关键结论与口径（8 条）（D05-deepen-081）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `idf.py partition-table && idf.py partition-table-flash` 的退出码/摘要，再决定是否修改配置或代码。记录 D05-deepen-081：对象无线 OTA 升级、签名与回滚，方法最小可复现构建，验收命令 `idf.py partition-table && idf.py partition-table-flash`。
2. **输入证据与上下文。** 把 ESP-IDF OTA 升级文档的适用版本、章节与本地 `idf.py partition-table && idf.py partition-table-flash` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 min-repro-ota-update-automation，来源锚点 ESP-IDF OTA 升级文档，算例/预算种子 2942 示例：帧长 70 B、CRC16=0x801E、RSSI -67 dBm、退避 4 s、输入约 462 token/输出约 182 token（示例单价折算 USD 0.000357）。
3. **事实参数与口径。** 参数与寄存器以 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED… 为准，写清单位、位宽与条件（如 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…）；涉及写 1 清除/只读位需回读确认。核验口径 D05-deepen-081：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D05-deepen-081：先执行 `idf.py partition-table && idf.py partition-table-flash` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。与异常路径；保留 `idf.py partition-table && idf.py partition-table-flash` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D05-deepen-081）：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：OTA 分区大小小于新镜像或分区表未更新；次级风险：HTTPS 服务器证书/时间校验失败。两者都应写成反例/失败注入并加入回归集。反例记录（D05-deepen-081）：OTA 分区大小小于新镜像或分区表未更新；次级风险 HTTPS 服务器证书/时间校验失败。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D05-deepen-081）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `idf.py partition-table && idf.py partition-table-flash` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D05-deepen-081）：下次重跑 `idf.py partition-table && idf.py partition-table-flash`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D05-deepen-081）

以下命令按无线 OTA 升级、签名与回滚与最小可复现构建的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-081）（补充：见「深化：最小可复现构建：无线 OTA 升级、签名与回滚场景的操作与验收——自动化脚本与批处理」）。

```bash
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
openssl dgst -sha256 build/app.bin
python3 -m esptool --chip esp32s3 -p /dev/ttyUSB0 flash_id
idf.py -p /dev/ttyUSB0 monitor
# 最小可复现构建 记录：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 2942 示例：帧长 70 B、CRC16=0x801E、RSSI -67 dBm、退避 4 s、输入约 462 token/输出约 182 token（示例单价折算 USD 0.000357）
sha256sum evidence_D05-deepen-081.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-081）

```text
# 观测点：HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查
# 假设 1：OTA 分区大小小于新镜像或分区表未更新
# 假设 2：HTTPS 服务器证书/时间校验失败
# 预期日志样例：E (4210) esp_https_ota: HTTP client perform failed, code=0xffff
# 注入/回退：断网 10 s → 采集证据 → 恢复环境
# 判定：从 N-1 升到 N 后重启运行新版本且版本号正确
# 方法要点：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。；写 run.sh：烧录指定 commit → 按固定顺序上电 → 等待固定秒数 → 采集日志/抓包。
```

## 检查维度对照（D05-deepen-081）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：最小可复现构建：无线 OTA 升级…」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「深化：最小可复现构建：无线 OTA 升级…」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「深化：最小可复现构建：无线 OTA 升级…」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「深化：最小可复现构建：无线 OTA 升级…」核对：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。| 是否满足「列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。」 | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D05-deepen-081） |
| 检查维度 5 | 「深化：最小可复现构建：无线 OTA 升级…」核对：写 run.sh：烧录指定 commit → 按固定顺序上电 →… | 是否满足「写 run.sh：烧录指定 commit → 按固定顺序上电 → 等待固定秒数 →… | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D05-deepen-081） |

## 时间窗口与预算（D05-deepen-081）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 462 token / 输出约 182 token | 按示例单价折算 USD 0.000357；种子 2942 示例：帧长 70 B、CRC16=0x801E、RSSI -67 dBm、退避 4 s、输入约 462 token/输出约 182 token（示例单价折算 USD 0.000357） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -67 dBm，帧长 70 B，CRC16=0x801E | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-081 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D05-deepen-081）

- **误区 1：** 把「OTA 分区大小小于新镜像或分区表未更新」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-081）。纠正：HTTPS 服务器证书/时间校验失败（记录 D05-deepen-081）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF OTA 升级文档的适用版本/章节需与无线 OTA 升级、签名与回滚匹配（D05-deepen-081）。纠正：写入后未调用 esp_ota_set_boot_partition 或未确认有效（记录 D05-deepen-081）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 HTTPS 服务器证书/时间校验失败，必须保留失败输出与 diff（D05-deepen-081）。纠正：复现依赖手工步骤或特定手机/路由器环境，换人即失效（记录 D05-deepen-081）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2942 示例：帧长 70 B、CRC16=0x801E、RSSI -67 dBm、退避 4 s、输入约 462 token/输出约 182 token（示例单价折算 USD 0.000357） 仅作口径说明，上板需仪器与环境记录（D05-deepen-081）。纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D05-deepen-081）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-081）。纠正：HTTPS 服务器证书/时间校验失败（记录 D05-deepen-081）。

## 验收核对表（D05-deepen-081）

- [ ] 列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。（D05-deepen-081）
- [ ] 写 run.sh：烧录指定 commit → 按固定顺序上电 → 等待固定秒数 → 采集日志/抓包。（D05-deepen-081）
- [ ] 连续运行 ≥10 次统计复现率，低于 80% 时继续收敛变量。（D05-deepen-081）
- [ ] 把最小复现目录、hex/elf 校验和与网络拓扑图归档到证据目录。（D05-deepen-081）
- [ ] 从 N-1 升到 N 后重启运行新版本且版本号正确（D05-deepen-081）
- [ ] 断网/断电注入后设备仍能回滚启动（D05-deepen-081）
- [ ] 已保存 `idf.py partition-table && idf.py partition-table-flash` 的原始输出、退出码与版本/日期（2026-12-16）（D05-deepen-081）
- [ ] 已核对 ESP-IDF OTA 升级文档的适用版本/章节并标注来源（D05-deepen-081）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-081）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-081）

## 关联页面（D05-deepen-081）

- 基础页：[r05-081-min-repro-ota-update.md](r05-081-min-repro-ota-update.md)
- 同模块关联：[r05-deepen-099-register-diff-at-uart-team-seat.md](r05-deepen-099-register-diff-at-uart-team-seat.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与访问日期（D05-deepen-081）

以下来源用于「深化：最小可复现构建：无线 OTA 升级…」 口径核对（记录 D05-deepen-081），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-081）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-081）
- ESP-IDF Secure Boot v2 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-081）
- ESP-IDF esp_http_client 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-081）
- ESP-IDF 系统时间文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-081）
- RFC 9110 HTTP 语义：[https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-081）

---

**上一篇**：[以太网 PHY/RJ45 链路与 RMII：修复验证与回归防复发排错手册——弱网与并发压测](./r05-deepen-080-fix-regression-eth-phy-weaknet-stress.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助调试——无线 OTA 升级、签名与回滚×日志分级与断点调试——团队交接与知识沉淀](./r05-deepen-082-logs-breakpoints-ota-update-handoff.md)
