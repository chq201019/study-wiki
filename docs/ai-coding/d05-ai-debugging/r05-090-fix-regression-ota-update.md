---
title: "面向OTA 升级的修复验证与回归防复发全流程"
description: "无线 OTA 升级、签名与回滚场景下的修复验证与回归防复发：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "ota-update", "topic/ota"]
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

# 面向OTA 升级的修复验证与回归防复发全流程

「面向OTA 升级的修复验证与回归防复发全流程」不假设读者已记住手册细节，因此把对象「无线 OTA 升级、签名与回滚」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-090）。本页按修复验证与回归防复发组织：验收命令为 `idf.py partition-table && idf.py partition-table-flash`，通过标准为「保存修复前失败日志与基线指标（补充：见「面向OTA 升级的修复验证与回归防复发全流程」）。」，核验日期 2026-12-16；算例口径种子 3802 示例：帧长 90 B、CRC16=0x4EBA、RSSI -47 dBm、退避 4 s、输入约 1322 token/输出约 562 token（示例单价折算 USD 0.001071）。

## 事实速查与参数表：面向OTA 升级的修复验证与回归防复发全…（D05-new-090）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 无线 OTA 升级、签名与回滚 · 记录 D05-new-090 |
| 主题焦点 | 无线 OTA 升级、签名与回滚场景下的修复验证与回归防复发：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-090 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D05-new-090 |
| 寄存器/环境/约束 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… · 记录 D05-new-090 |
| 主验证命令 | `idf.py partition-table && idf.py partition-table-flash` · 记录 D05-new-090 |
| 验收指标 | 保存修复前失败日志与基线指标。· 记录 D05-new-090 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D05-new-090 |

## 故障现象与参数对照：面向OTA 升级的修复验证与回归防复发全流程（D05-new-090）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D05-new-090） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3802 示例：帧长 90 B、CRC16=0x4EBA、RSSI -47 dBm、退避 4 s、输入约 1322 token/输出约 562 token（示例单价折算 USD 0.001071） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-090 的版本、链接与复查周期 |

## 10 条具体事实（D05-new-090）

- **事实 1：** ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D05-new-090）
- **事实 2：** ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D05-new-090）
- **事实 3：** 启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚。（D05-new-090）
- **事实 4：** esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D05-new-090）
- **事实 5：** OTA 前应通过 esp_ota_get_next_update_partition 获取非活动分区，并确认分区大小 ≥ 新镜像大小。（D05-new-090）
- **事实 6：** 修复前必须先复现失败并保存日志，修复后在同一环境跑同一用例确认由失败变通过。（D05-new-090）
- **事实 7：** 改动遵循最小化：只改根因相关代码，不顺手重构无关模块，diff 可逐行解释。（D05-new-090）
- **事实 8：** 回归用例应加入自动化测试/CI，覆盖原始故障与至少两个相邻边界。（D05-new-090）
- **事实 9：** 验证通过需同时检查错误计数、内存/句柄、功耗或延迟等非功能指标未退化。（D05-new-090）
- **事实 10：** 种子 3802 示例：帧长 90 B、CRC16=0x4EBA、RSSI -47 dBm、退避 4 s、输入约 1322 token/输出约 562 token（示例单价折算 USD 0.001071）（D05-new-090）

## 场景拆解与工程边界：面向OTA 升级的修复验证与回归防复发全…（D05-new-090）

围绕「面向OTA 升级的修复验证与回归防复发全流程」（记录 D05-new-090），工程对象是无线 OTA 升级、签名与回滚，本轮用修复验证与回归防复发把现象、证据与验收拆成可复跑步骤，种子 3802 示例：帧长 90 B、CRC16=0x4EBA、RSSI -47 dBm、退避 4 s、输入约 1322 token/输出约 562 token（示例单价折算 USD 0.001071）。（记录 S3802-2468/1） 如果 ESP-IDF OTA 升级文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S3802-2468/2）

围绕 D05-new-090，写入后未调用 esp_ota_set_boot_partition 或未确认有效；该条对应记录编号 S3802-2468。复核清单第 D05-new-090 项：保存修复前失败日志与基线指标（编号 S3802-2468）。现场记录要点：运行复现脚本 + 回归套件 + 压力/弱网测试；填写时附上 D05-new-090 与编号 S3802-2468。

针对修复验证与回归防复发的落地：记录根因、修复与复查日期，更新知识库与检查清单；把 D05-new-090 的判定结果写入 S3802-2468。在无线 OTA 升级、签名与回滚任务里，ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED（补充：见「面向OTA 升级的修复验证与回归防复发全流程」）。（D05-new-090），随后用 D05-new-090/S3802-2468 的记录对照预期。编号 S3802-2468（D05-new-090）的算例条件：CRC16=0x4EBA，帧长 90 B，信号 -47 dBm，重试退避 4 s，预算 1322+562 token（USD 0.001071）。

如果 ESP-IDF OTA 升级文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「面向OTA 升级的修复验证与回归防复发全流程」）。（记录 S3802-2468/3） 最终交付包含：证据包、命令记录、种子 3802 示例：帧长 90 B、CRC16=0x4EBA、RSSI -47 dBm、退避 4 s、输入约 1322 token/输出约 562 token（示例单价折算 USD 0.001071） 的预算说明、风险清单与验收签字。（记录 S3802-2468/4）

对 D05-new-090 的验收而言，esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D05-new-090）；核对通过后登记 S3802-2468。面向无线 OTA 升级、签名与回滚的交叉验证：修复前必须先复现失败并保存日志，修复后在同一环境跑同一用例确认由失败变通过。（D05-new-090），与 S3802-2468 对应的日志/抓包时间窗一并归档（D05-new-090）。复核清单第 D05-new-090 项：回归用例应加入自动化测试/CI，覆盖原始故障与至少两个相邻边界。（D05-new-090）（编号 S3802-2468）。本页 D05-new-090 的种子算例（S3802-2468）：帧长 90 B、CRC16=0x4EBA、RSSI -47 dBm、退避 4 s、输入约 1322 token/输出约 562 token（USD 0.001071）。

本页 D05-new-090 处理「面向OTA 升级的修复验证与回归防复发全流程」，对象锁定为无线 OTA 升级、签名与回滚，方法以修复验证与回归防复发为主线，先固定种子 3802 示例：帧长 90 B、CRC16=0x4EBA、RSSI -47 dBm、退避 4 s、输入约 1322 token/输出约 562 token（示例单价折算 USD 0.001071）。（记录 S3802-2468/5） 本页 D05-new-090 的种子算例（S3802-2468）：帧长 90 B、CRC16=0x4EBA、RSSI -47 dBm、退避 4 s、输入约 1322 token/输出约 562 token（USD 0.001071）。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「面向OTA 升级的修复验证与回归防复发全流程」）。（记录 S3802-2468/6）

对 D05-new-090 而言，种子 3802 示例：帧长 90 B、CRC16=0x4EBA、RSSI -47 dBm、退避 4 s、输入约 1322 token/输出约 562 token（示例单价折算 USD 0.001071）（D05-new-090），这是后续判定与回归的依据（S3802-2468）。从风险控制角度，esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认；CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE；在 D05-new-090 中把它写成失败注入或回归用例（S3802-2468）。对 D05-new-090 而言，HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查，这是后续判定与回归的依据（S3802-2468）。

## 核心操作要点（8 条）（D05-new-090）

1. **范围与完成定义。** 「面向OTA 升级的修复验证与回归防复发全流程」的第一约束是边界：对象无线 OTA 升级、签名与回滚，方法修复验证与回归防复发，禁止把示例值当实测，任何范围外优化另立任务。记录 D05-new-090：对象无线 OTA 升级、签名与回滚，方法修复验证与回归防复发，验收命令 `idf.py partition-table && idf.py partition-table-flash`。
2. **输入证据与上下文。** 把 ESP-IDF OTA 升级文档的适用版本、章节与本地 `idf.py partition-table && idf.py partition-table-flash` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 fix-regression-ota-update，来源锚点 ESP-IDF OTA 升级文档，算例/预算种子 3802 示例：帧长 90 B、CRC16=0x4EBA、RSSI -47 dBm、退避 4 s、输入约 1322 token/输出约 562 token（示例单价折算 USD 0.001071）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF OTA 升级文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D05-new-090：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D05-new-090：先执行 `idf.py partition-table && idf.py partition-table-flash` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖保存修复前失败日志与基线指标。与异常路径；保留 `idf.py partition-table && idf.py partition-table-flash` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D05-new-090）：保存修复前失败日志与基线指标。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D05-new-090）：OTA 分区大小小于新镜像或分区表未更新；次级风险 HTTPS 服务器证书/时间校验失败。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 3802 示例：帧长 90 B、CRC16=0x4EBA、RSSI -47 dBm、退避 4 s、输入约 1322 token/输出约 562 token（示例单价折算 USD 0.001071） 记录。边界记录（D05-new-090）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `idf.py partition-table && idf.py partition-table-flash` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D05-new-090）：下次重跑 `idf.py partition-table && idf.py partition-table-flash`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D05-new-090）

以下命令按无线 OTA 升级、签名与回滚与修复验证与回归防复发的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-090）（补充：见「面向OTA 升级的修复验证与回归防复发全流程」）。

```bash
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
openssl dgst -sha256 build/app.bin
python3 -m esptool --chip esp32s3 -p /dev/ttyUSB0 flash_id
idf.py -p /dev/ttyUSB0 monitor
# 修复验证与回归防复发 记录：保存修复前失败日志与基线指标。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 3802 示例：帧长 90 B、CRC16=0x4EBA、RSSI -47 dBm、退避 4 s、输入约 1322 token/输出约 562 token（示例单价折算 USD 0.001071）
sha256sum evidence_D05-new-090.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-090）

```text
# 观测点：HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查
# 假设 1：OTA 分区大小小于新镜像或分区表未更新
# 假设 2：HTTPS 服务器证书/时间校验失败
# 预期日志样例：E (4210) esp_https_ota: HTTP client perform failed, code=0xffff
# 注入/回退：断网 10 s → 采集证据 → 恢复环境
# 判定：从 N-1 升到 N 后重启运行新版本且版本号正确
# 方法要点：保存修复前失败日志与基线指标。；实施最小修复，逐行审查 diff 与副作用。
```

## 判定矩阵与证据（D05-new-090）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「面向OTA 升级的修复验证与回归防复发全流程」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「面向OTA 升级的修复验证与回归防复发全流程」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「面向OTA 升级的修复验证与回归防复发全流程」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「面向OTA 升级的修复验证与回归防复发全流程」核对：保存修复前失败日志与基线指标。| 是否满足「保存修复前失败日志与基线指标。」 | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D05-new-090） |
| 检查维度 5 | 「面向OTA 升级的修复验证与回归防复发全流程」核对：实施最小修复，逐行审查 diff 与副作用。| 是否满足「实施最小修复，逐行审查 diff 与副作用。」 | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D05-new-090） |

## token/重试预算表（D05-new-090）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1322 token / 输出约 562 token | 按示例单价折算 USD 0.001071；种子 3802 示例：帧长 90 B、CRC16=0x4EBA、RSSI -47 dBm、退避 4 s、输入约 1322 token/输出约 562 token（示例单价折算 USD 0.001071） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -47 dBm，帧长 90 B，CRC16=0x4EBA | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-090 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D05-new-090）

- **误区 1：** 把「OTA 分区大小小于新镜像或分区表未更新」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-090）。纠正：HTTPS 服务器证书/时间校验失败（记录 D05-new-090）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF OTA 升级文档的适用版本/章节需与无线 OTA 升级、签名与回滚匹配（D05-new-090）。纠正：写入后未调用 esp_ota_set_boot_partition 或未确认有效（记录 D05-new-090）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 HTTPS 服务器证书/时间校验失败，必须保留失败输出与 diff（D05-new-090）。纠正：只验证成功路径不跑回归；改了配置未同步文档；临时绕过未登记导致复发（记录 D05-new-090）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3802 示例：帧长 90 B、CRC16=0x4EBA、RSSI -47 dBm、退避 4 s、输入约 1322 token/输出约 562 token（示例单价折算 USD 0.001071） 仅作口径说明，上板需仪器与环境记录（D05-new-090）。纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D05-new-090）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-090）。纠正：HTTPS 服务器证书/时间校验失败（记录 D05-new-090）。

## 核对清单（D05-new-090）

- [ ] 保存修复前失败日志与基线指标。（D05-new-090）
- [ ] 实施最小修复，逐行审查 diff 与副作用。（D05-new-090）
- [ ] 运行复现脚本 + 回归套件 + 压力/弱网测试。（D05-new-090）
- [ ] 记录根因、修复与复查日期，更新知识库与检查清单。（D05-new-090）
- [ ] 从 N-1 升到 N 后重启运行新版本且版本号正确（D05-new-090）
- [ ] 断网/断电注入后设备仍能回滚启动（D05-new-090）
- [ ] 已保存 `idf.py partition-table && idf.py partition-table-flash` 的原始输出、退出码与版本/日期（2026-12-16）（D05-new-090）
- [ ] 已核对 ESP-IDF OTA 升级文档的适用版本/章节并标注来源（D05-new-090）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-090）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-090）

## 关联页面（D05-new-090）

- 配套深化页：[r05-deepen-090-fix-regression-ota-update-cross-tool.md](r05-deepen-090-fix-regression-ota-update-cross-tool.md)
- 同模块关联：[r05-012-logs-breakpoints-ble-gatt.md](r05-012-logs-breakpoints-ble-gatt.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与访问日期（D05-new-090）

以下来源用于「面向OTA 升级的修复验证与回归防复发全流程」 口径核对（记录 D05-new-090），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-090）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-090）
- ESP-IDF Secure Boot v2 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-090）
- ESP-IDF esp_http_client 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-090）
- ESP-IDF 系统时间文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-090）
- RFC 9110 HTTP 语义：[https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-090）

---

**上一篇**：[无线 OTA 升级、签名与回滚寄存器/配置差异对比：证据、命令与回归](./r05-089-register-diff-ota-update.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[串口 AT 模组与 UART 日志排错的最小可复现构建：AI 辅助调试实战](./r05-091-min-repro-at-uart.md)
