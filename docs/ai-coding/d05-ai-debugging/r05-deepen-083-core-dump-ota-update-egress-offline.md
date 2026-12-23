---
title: "深化：无线 OTA 升级、签名与回滚 Core Dump 与回溯分析：证据、命令与回归——网络出口、代理与离线回退"
description: "网络出口、代理与离线回退：围绕「无线 OTA 升级、签名与回滚 Core Dump 与回溯分析：证据、命令与回归」补充无线 OTA 升级、签名与回滚的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "ota-update", "topic/ota"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-083-core-dump-ota-update.md"
sources:
  - "ESP-IDF OTA 升级文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 分区表文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Secure Boot v2 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_http_client 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 系统时间文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9110 HTTP 语义 · https://www.rfc-editor.org/rfc/rfc9110.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 无线 OTA 升级、签名与回滚 Core Dump 与回溯分析：证据、命令与回归——网络出口、代理与离线回退

「深化：无线 OTA 升级、签名与回滚 Core Dump 与回溯分析：证据、命令与回归——网络出口、代理与离线回退」不假设读者已记住手册细节，因此把对象「无线 OTA 升级、签名与回滚」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-083）。本页按 Core Dump 与回溯分析组织：验收命令为 `idf.py partition-table && idf.py partition-table-flash`，通过标准为「复现故障并保存完整日志与 coredump（flash 读取或 UART base64）（补充：见「深化：无线 OTA 升级、签名与回滚 Core Dump 与回溯分析：证据、命令与回归——网络出口、代理与离线回退」）。」，核验日期 2026-12-16；算例口径种子 3136 示例：帧长 24 B、CRC16=0xB840、RSSI -41 dBm、退避 2 s、输入约 656 token/输出约 376 token（示例单价折算 USD 0.000648）。

## 场景事实卡：深化：无线 OTA 升级、签名与回滚…（D05-deepen-083）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 无线 OTA 升级、签名与回滚 · 记录 D05-deepen-083 |
| 主题焦点 | 网络出口、代理与离线回退：围绕「无线 OTA 升级、签名与回滚 Core Dump 与回溯分析：证据、命令与回归」补充无线 OTA 升级、签名与回滚的失败假设复盘、跨工具对照、弱网/并发注入与回归证据 · 记录 D05-deepen-083 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D05-deepen-083 |
| 寄存器/环境/约束 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… · 记录 D05-deepen-083 |
| 主验证命令 | `idf.py partition-table && idf.py partition-table-flash` · 记录 D05-deepen-083 |
| 验收指标 | 复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。· 记录 D05-deepen-083 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D05-deepen-083 |

## 现场速查卡：深化：无线 OTA 升级、签名与回滚…（D05-deepen-083）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D05-deepen-083） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3136 示例：帧长 24 B、CRC16=0xB840、RSSI -41 dBm、退避 2 s、输入约 656 token/输出约 376 token（示例单价折算 USD 0.000648） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-083 的版本、链接与复查周期 |

## 数据与来源事实（D05-deepen-083）

- **事实 1：** ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D05-deepen-083）
- **事实 2：** ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D05-deepen-083）
- **事实 3：** 启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚。（D05-deepen-083）
- **事实 4：** esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D05-deepen-083）
- **事实 5：** OTA 前应通过 esp_ota_get_next_update_partition 获取非活动分区，并确认分区大小 ≥ 新镜像大小。（D05-deepen-083）
- **事实 6：** ESP-IDF 支持 coredump 到 flash/UART，开启 CONFIG_ESP_COREDUMP_ENABLE 并预留分区。（D05-deepen-083）
- **事实 7：** espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf 可还原任务栈、寄存器与回溯。（D05-deepen-083）
- **事实 8：** Cortex-M 用 CFSR/HFSR/MMFAR/BFAR 判定总线错误、入栈错误或非法指令。（D05-deepen-083）
- **事实 9：** addr2line 需要与固件完全一致的 ELF（同一次构建），否则行号与函数名错误。（D05-deepen-083）
- **事实 10：** 种子 3136 示例：帧长 24 B、CRC16=0xB840、RSSI -41 dBm、退避 2 s、输入约 656 token/输出约 376 token（示例单价折算 USD 0.000648）（D05-deepen-083）

## 对象拆解与边界：深化：无线 OTA 升级、签名与回滚…（D05-deepen-083）

页面 D05-deepen-083 以无线 OTA 升级、签名与回滚为中心，不做范围外改动；主线 Core Dump 与回溯分析，种子 3136 示例：帧长 24 B、CRC16=0xB840、RSSI -41 dBm、退避 2 s、输入约 656 token/输出约 376 token（示例单价折算 USD 0.000648）。（记录 S3136-2045/1） 事实依据来自 ESP-IDF OTA 升级文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…。（记录 S3136-2045/2）

围绕 D05-deepen-083，ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D05-deepen-083）；该条对应记录编号 S3136-2045。对 D05-deepen-083 而言，启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚。（D05-deepen-083），这是后续判定与回归的依据（S3136-2045）。现场核对项（D05-deepen-083）：OTA 前应通过 esp_ota_get_next_update_partition 获取非活动分区，并确认分区大小 ≥ 新镜像大小。（D05-deepen-083），同时保留 S3136-2045 的原始输出。

面向无线 OTA 升级、签名与回滚的交叉验证：ESP-IDF 支持 coredump 到 flash/UART，开启 CONFIG_ESP_COREDUMP_ENABLE 并预留分区。（D05-deepen-083），与 S3136-2045 对应的日志/抓包时间窗一并归档（D05-deepen-083）。从无线 OTA 升级、签名与回滚的观测点出发，Cortex-M 用 CFSR/HFSR/MMFAR/BFAR 判定总线错误、入栈错误或非法指令。（D05-deepen-083）；D05-deepen-083 的复跑结果记入 S3136-2045。记录 D05-deepen-083/S3136-2045 的示例参数：24 B 帧、0xB840 校验、-41 dBm、2 s 退避、656/376 token（USD 0.000648）。

若日志或抓包与预期不符，先复核 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED… 与版本信息，再调整假设（D05-deepen-083）（补充：见「深化：无线 OTA 升级、签名与回滚 Core Dump 与回溯分析：证据、命令与回归——网络出口、代理与离线回退」）。（记录 S3136-2045/3） 完成后把本页 D05-deepen-083 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S3136-2045/4）

具体到 D05-deepen-083：种子 3136 示例：帧长 24 B、CRC16=0xB840、RSSI -41 dBm、退避 2 s、输入约 656 token/输出约 376 token（示例单价折算 USD 0.000648）（D05-deepen-083）。结合无线 OTA 升级、签名与回滚的现场条件，esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认；CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE；在 D05-deepen-083 中以 `idf.py partition-table && idf.py partition-table-flash` 复验并登记 S3136-2045。把以下内容写入 D05-deepen-083 的复现记录：HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查（S3136-2045）。本页 S3136-2045 复算样例：0xB840（CRC16）、24 B 载荷、-41 dBm、2 s、656/376 token、USD 0.000648，记录于 D05-deepen-083。

阅读「深化：无线 OTA 升级、签名与回滚 Core Dump 与回溯分析：证据、命令与回归——网络出口…」（D05-deepen-083）前先确认 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…，再按 Core Dump 与回溯分析收集证据并运行 `idf.py partition-table && idf.py partition-table-flash`。（记录 S3136-2045/5） 编号 S3136-2045（D05-deepen-083）的算例条件：CRC16=0xB840，帧长 24 B，信号 -41 dBm，重试退避 2 s，预算 656+376 token（USD 0.000648）。本页算例/预算口径：种子 3136 示例：帧长 24 B、CRC16=0xB840、RSSI -41 dBm、退避 2 s、输入约 656 token/输出约 376 token（示例单价折算 USD 0.000648）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S3136-2045/6）

本页证据要求写明：典型故障现象：写到 99% 重启后仍运行旧版本，并据此记录 S3136-2045。结合无线 OTA 升级、签名与回滚的现场条件，日志样例：E (4210) esp_https_ota: HTTP client perform failed, code=0xffff；在 D05-deepen-083 中以 `idf.py partition-table && idf.py partition-table-flash` 复验并登记 S3136-2045。现场记录要点：日志样例：I (8200) esp_ota_ops: Written 1024/1024 KB；填写时附上 D05-deepen-083 与编号 S3136-2045。

## 关键要点（8 条）（D05-deepen-083）

1. **范围与完成定义。** 处理「深化：无线 OTA 升级、签名与回滚 Core Dump 与回溯分析：证据、命令与回归——网络出口…」时先固定完成定义：以 `idf.py partition-table && idf.py partition-table-flash` 复跑并满足「复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。」，改动范围限定在无线 OTA 升级、签名与回滚，不顺手修改无关模块。记录 D05-deepen-083：对象无线 OTA 升级、签名与回滚，方法 Core Dump 与回溯分析，验收命令 `idf.py partition-table && idf.py partition-table-flash`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF OTA 升级文档，噪声日志先裁剪并保留行号。本页输入标识 core-dump-ota-update-egress-offline，来源锚点 ESP-IDF OTA 升级文档，算例/预算种子 3136 示例：帧长 24 B、CRC16=0xB840、RSSI -41 dBm、退避 2 s、输入约 656 token/输出约 376 token（示例单价折算 USD 0.000648）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 3136 示例：帧长 24 B、CRC16=0xB840、RSSI -41 dBm、退避 2 s、输入约 656 token/输出约 376 token（示例单价折算 USD 0.000648） 仅用于说明计算口径。核验口径 D05-deepen-083：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `idf.py partition-table && idf.py partition-table-flash` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D05-deepen-083：先执行 `idf.py partition-table && idf.py partition-table-flash` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。与异常路径；保留 `idf.py partition-table && idf.py partition-table-flash` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D05-deepen-083）：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D05-deepen-083）：OTA 分区大小小于新镜像或分区表未更新；次级风险 HTTPS 服务器证书/时间校验失败。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D05-deepen-083）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D05-deepen-083）：下次重跑 `idf.py partition-table && idf.py partition-table-flash`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D05-deepen-083）

以下命令按无线 OTA 升级、签名与回滚与 Core Dump 与回溯分析的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-083）（补充：见「深化：无线 OTA 升级、签名与回滚 Core Dump 与回溯分析：证据、命令与回归——网络出口、代理与离线回退」）。

```bash
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
openssl dgst -sha256 build/app.bin
python3 -m esptool --chip esp32s3 -p /dev/ttyUSB0 flash_id
idf.py -p /dev/ttyUSB0 monitor
# Core Dump 与回溯分析 记录：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 3136 示例：帧长 24 B、CRC16=0xB840、RSSI -41 dBm、退避 2 s、输入约 656 token/输出约 376 token（示例单价折算 USD 0.000648）
sha256sum evidence_D05-deepen-083.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-083）

```text
# 观测点：HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查
# 假设 1：OTA 分区大小小于新镜像或分区表未更新
# 假设 2：HTTPS 服务器证书/时间校验失败
# 预期日志样例：E (4210) esp_https_ota: HTTP client perform failed, code=0xffff
# 注入/回退：断网 10 s → 采集证据 → 恢复环境
# 判定：从 N-1 升到 N 后重启运行新版本且版本号正确
# 方法要点：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。；确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。
```

## 风险与证据矩阵（D05-deepen-083）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：无线 OTA 升级、签名与回滚 Core…」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「深化：无线 OTA 升级、签名与回滚 Core…」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「深化：无线 OTA 升级、签名与回滚 Core…」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「深化：无线 OTA 升级、签名与回滚 Core…」核对：复现故障并保存完整日志与 coredump（flash 读取或… | 是否满足「复现故障并保存完整日志与 coredump（flash 读取或 UART base64）… | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D05-deepen-083） |
| 检查维度 5 | 「深化：无线 OTA 升级、签名与回滚 Core…」核对：确认 ELF 与固件版本哈希一致，运行 espcoredump… | 是否满足「确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。」 | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D05-deepen-083） |

## 预算与权限边界表（D05-deepen-083）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 656 token / 输出约 376 token | 按示例单价折算 USD 0.000648；种子 3136 示例：帧长 24 B、CRC16=0xB840、RSSI -41 dBm、退避 2 s、输入约 656 token/输出约 376 token（示例单价折算 USD 0.000648） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -41 dBm，帧长 24 B，CRC16=0xB840 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-083 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D05-deepen-083）

- **误区 1：** 把「OTA 分区大小小于新镜像或分区表未更新」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-083）。纠正：HTTPS 服务器证书/时间校验失败（记录 D05-deepen-083）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF OTA 升级文档的适用版本/章节需与无线 OTA 升级、签名与回滚匹配（D05-deepen-083）。纠正：写入后未调用 esp_ota_set_boot_partition 或未确认有效（记录 D05-deepen-083）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 HTTPS 服务器证书/时间校验失败，必须保留失败输出与 diff（D05-deepen-083）。纠正：用错 ELF 版本导致回溯全部错位；coredump 未脱敏即上传公共工单（记录 D05-deepen-083）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3136 示例：帧长 24 B、CRC16=0xB840、RSSI -41 dBm、退避 2 s、输入约 656 token/输出约 376 token（示例单价折算 USD 0.000648） 仅作口径说明，上板需仪器与环境记录（D05-deepen-083）。纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D05-deepen-083）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-083）。纠正：HTTPS 服务器证书/时间校验失败（记录 D05-deepen-083）。

## 验收检查清单（D05-deepen-083）

- [ ] 复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。（D05-deepen-083）
- [ ] 确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。（D05-deepen-083）
- [ ] 检查线程/任务栈与异常寄存器，定位野指针/栈溢出/非法访问。（D05-deepen-083）
- [ ] 修复后用同一压力用例回归并确认不再产生新的 coredump。（D05-deepen-083）
- [ ] 从 N-1 升到 N 后重启运行新版本且版本号正确（D05-deepen-083）
- [ ] 断网/断电注入后设备仍能回滚启动（D05-deepen-083）
- [ ] 已保存 `idf.py partition-table && idf.py partition-table-flash` 的原始输出、退出码与版本/日期（2026-12-16）（D05-deepen-083）
- [ ] 已核对 ESP-IDF OTA 升级文档的适用版本/章节并标注来源（D05-deepen-083）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-083）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-083）

## 参考与互链（D05-deepen-083）

- 基础页：[r05-083-core-dump-ota-update.md](r05-083-core-dump-ota-update.md)
- 同模块关联：[r05-deepen-005-hypothesis-loop-wifi-provision-upgrade-regression.md](r05-deepen-005-hypothesis-loop-wifi-provision-upgrade-regression.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与核验日期（D05-deepen-083）

以下来源用于「深化：无线 OTA 升级、签名与回滚 Core Dump…」 口径核对（记录 D05-deepen-083），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-083）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-083）
- ESP-IDF Secure Boot v2 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-083）
- ESP-IDF esp_http_client 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-083）
- ESP-IDF 系统时间文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-083）
- RFC 9110 HTTP 语义：[https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-083）

---

**上一篇**：[AI 辅助调试——无线 OTA 升级、签名与回滚×日志分级与断点调试——团队交接与知识沉淀](./r05-deepen-082-logs-breakpoints-ota-update-handoff.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[面向OTA 升级的Git Bisect 二分定位全流程——抓包/串口命令审批与沙箱](./r05-deepen-084-git-bisect-ota-update-capture-perm.md)
