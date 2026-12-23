---
title: "AI 辅助调试——无线 OTA 升级、签名与回滚×日志分级与断点调试"
description: "无线 OTA 升级、签名与回滚场景下的日志分级与断点调试：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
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

# AI 辅助调试——无线 OTA 升级、签名与回滚×日志分级与断点调试

「AI 辅助调试——无线 OTA 升级、签名与回滚×日志分级与断点调试」不假设读者已记住手册细节，因此把对象「无线 OTA 升级、签名与回滚」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-082）。本页按日志分级与断点调试组织：验收命令为 `idf.py partition-table && idf.py partition-table-flash`，通过标准为「在状态入口/出口、错误分支与超时点加结构化日志（键=值）（补充：见「AI 辅助调试——无线 OTA 升级、签名与回滚×日志分级与断点调试」）。」，核验日期 2026-12-16；算例口径种子 3026 示例：帧长 34 B、CRC16=0x6E32、RSSI -41 dBm、退避 2 s、输入约 546 token/输出约 266 token（示例单价折算 USD 0.000483）。

## 对象、参数与验收锚点：AI 辅助调试——无线 OTA 升级…（D05-new-082）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 无线 OTA 升级、签名与回滚 · 记录 D05-new-082 |
| 主题焦点 | 无线 OTA 升级、签名与回滚场景下的日志分级与断点调试：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-082 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D05-new-082 |
| 寄存器/环境/约束 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… · 记录 D05-new-082 |
| 主验证命令 | `idf.py partition-table && idf.py partition-table-flash` · 记录 D05-new-082 |
| 验收指标 | 在状态入口/出口、错误分支与超时点加结构化日志（键=值）。· 记录 D05-new-082 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D05-new-082 |

## 故障现象与参数对照：AI 辅助调试——无线 OTA 升级…（D05-new-082）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D05-new-082） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3026 示例：帧长 34 B、CRC16=0x6E32、RSSI -41 dBm、退避 2 s、输入约 546 token/输出约 266 token（示例单价折算 USD 0.000483） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-082 的版本、链接与复查周期 |

## 本页事实清单（D05-new-082）

- **事实 1：** ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D05-new-082）
- **事实 2：** ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D05-new-082）
- **事实 3：** 启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚。（D05-new-082）
- **事实 4：** esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D05-new-082）
- **事实 5：** OTA 前应通过 esp_ota_get_next_update_partition 获取非活动分区，并确认分区大小 ≥ 新镜像大小。（D05-new-082）
- **事实 6：** 日志级别按 ERR/WARN/INFO/DEBUG 输出，网络故障定位至少保留 ERR/WARN/INFO 且默认不输出每包 DEBUG。（D05-new-082）
- **事实 7：** 日志必须带单调时间戳（ms）、模块名、任务名与上下文键（如 conn_id/client_id），否则无法对齐多任务。（D05-new-082）
- **事实 8：** 断点优先下在状态转换函数（如 wifi_event_handler、mqtt_event_handler、tcp_err）而不是循环体。（D05-new-082）
- **事实 9：** gdb/lldb 条件断点可按 errno、len 或句柄过滤；嵌入式用 J-Link/ST-Link 或 idf.py monitor 加 backtrace。（D05-new-082）
- **事实 10：** 种子 3026 示例：帧长 34 B、CRC16=0x6E32、RSSI -41 dBm、退避 2 s、输入约 546 token/输出约 266 token（示例单价折算 USD 0.000483）（D05-new-082）

## 场景拆解与适用边界：AI 辅助调试——无线 OTA 升级…（D05-new-082）

本页 D05-new-082 处理「AI 辅助调试——无线 OTA 升级、签名与回滚×日志分级与断点调试」，对象锁定为无线 OTA 升级、签名与回滚，方法以日志分级与断点调试为主线，先固定种子 3026 示例：帧长 34 B、CRC16=0x6E32、RSSI -41 dBm、退避 2 s、输入约 546 token/输出约 266 token（示例单价折算 USD 0.000483）。（记录 S3026-5848/1） 把正常与异常现象都转为可判定条目，并保存到无线 OTA 升级、签名与回滚的证据目录；参数 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…。（记录 S3026-5848/2）

现场核对项（D05-new-082）：启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚（补充：见「AI 辅助调试——无线 OTA 升级、签名与回滚×日志分级与断点调试」）。（D05-new-082），同时保留 S3026-5848 的原始输出。现场记录要点：OTA 前应通过 esp_ota_get_next_update_partition 获取非活动分区，并确认分区大小 ≥ 新镜像大小。（D05-new-082）；填写时附上 D05-new-082 与编号 S3026-5848。复核 D05-new-082 时逐字确认：日志必须带单调时间戳（ms）、模块名、任务名与上下文键（如 conn_id/client_id），否则无法对齐多任务。（D05-new-082）（S3026-5848）。

另一条可核验信息：断点优先下在状态转换函数（如 wifi_event_handler、mqtt_event_handler、tcp_err）而不是循环体。（D05-new-082）；它决定无线 OTA 升级、签名与回滚的排错顺序与回退点（D05-new-082 / S3026-5848）（补充：见「AI 辅助调试——无线 OTA 升级、签名与回滚×日志分级与断点调试」）。另一条可核验信息：种子 3026 示例：帧长 34 B、CRC16=0x6E32、RSSI -41 dBm、退避 2 s、输入约 546 token/输出约 266 token（示例单价折算 USD 0.000483）（D05-new-082）；它决定无线 OTA 升级、签名与回滚的排错顺序与回退点（D05-new-082 / S3026-5848）。本页 S3026-5848 复算样例：0x6E32（CRC16）、34 B 载荷、-41 dBm、2 s、546/266 token、USD 0.000483，记录于 D05-new-082。

若日志或抓包与预期不符，先复核 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED… 与版本信息，再调整假设（D05-new-082）（补充：见「AI 辅助调试——无线 OTA 升级、签名与回滚×日志分级与断点调试」）。（记录 S3026-5848/3） 最终交付包含：证据包、命令记录、种子 3026 示例：帧长 34 B、CRC16=0x6E32、RSSI -41 dBm、退避 2 s、输入约 546 token/输出约 266 token（示例单价折算 USD 0.000483） 的预算说明、风险清单与验收签字。（记录 S3026-5848/4）

对 D05-new-082 的验收而言，esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认；CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE；核对通过后登记 S3026-5848。执行日志分级与断点调试时注意：HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查；最终由 D05-new-082 的清单核验（S3026-5848）。本页证据要求写明：典型故障现象：写到 99% 重启后仍运行旧版本，并据此记录 S3026-5848。对 D05-new-082 的预算口径（S3026-5848）：输入 546 token、输出 266 token、折算 USD 0.000483；伴随 0x6E32/34 B/-41 dBm/2 s 的复算参数。

把「AI 辅助调试——无线 OTA 升级、签名与回滚×日志分级与断点调试」当作一次可复跑的小工程（D05-new-082）：对象无线 OTA 升级、签名与回滚，关键约束 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…，并用日志分级与断点调试固定变量。（记录 S3026-5848/5） 记录 D05-new-082/S3026-5848 的示例参数：34 B 帧、0x6E32 校验、-41 dBm、2 s 退避、546/266 token（USD 0.000483）。归档时保留成功路径、失败尝试与最终 diff；下次遇到同类无线 OTA 升级、签名与回滚故障先读本页清单避免重复踩坑（补充：见「AI 辅助调试——无线 OTA 升级、签名与回滚×日志分级与断点调试」）。（记录 S3026-5848/6）

对 D05-new-082 的验收而言，日志样例：E (4210) esp_https_ota: HTTP client perform failed, code=0xffff；核对通过后登记 S3026-5848。执行日志分级与断点调试时注意：日志样例：I (8200) esp_ota_ops: Written 1024/1024 KB；最终由 D05-new-082 的清单核验（S3026-5848）。把以下内容写入 D05-new-082 的复现记录：HTTPS 服务器证书/时间校验失败（S3026-5848）。

## 方法要点（8 条）（D05-new-082）

1. **范围与完成定义。** 处理「AI 辅助调试——无线 OTA 升级、签名与回滚×日志分级与断点调试」时先固定完成定义：以 `idf.py partition-table && idf.py partition-table-flash` 复跑并满足「在状态入口/出口、错误分支与超时点加结构化日志（键=值）。」，改动范围限定在无线 OTA 升级、签名与回滚，不顺手修改无关模块。记录 D05-new-082：对象无线 OTA 升级、签名与回滚，方法日志分级与断点调试，验收命令 `idf.py partition-table && idf.py partition-table-flash`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF OTA 升级文档，噪声日志先裁剪并保留行号。本页输入标识 logs-breakpoints-ota-update，来源锚点 ESP-IDF OTA 升级文档，算例/预算种子 3026 示例：帧长 34 B、CRC16=0x6E32、RSSI -41 dBm、退避 2 s、输入约 546 token/输出约 266 token（示例单价折算 USD 0.000483）。
3. **事实参数与口径。** 参数与寄存器以 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED… 为准，写清单位、位宽与条件（如 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…）；涉及写 1 清除/只读位需回读确认。核验口径 D05-new-082：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `idf.py partition-table && idf.py partition-table-flash` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D05-new-082：先执行 `idf.py partition-table && idf.py partition-table-flash` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D05-new-082）：在状态入口/出口、错误分支与超时点加结构化日志（键=值）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D05-new-082）：OTA 分区大小小于新镜像或分区表未更新；次级风险 HTTPS 服务器证书/时间校验失败。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D05-new-082）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D05-new-082）：下次重跑 `idf.py partition-table && idf.py partition-table-flash`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D05-new-082）

以下命令按无线 OTA 升级、签名与回滚与日志分级与断点调试的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-082）（补充：见「AI 辅助调试——无线 OTA 升级、签名与回滚×日志分级与断点调试」）。

```bash
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
openssl dgst -sha256 build/app.bin
python3 -m esptool --chip esp32s3 -p /dev/ttyUSB0 flash_id
idf.py -p /dev/ttyUSB0 monitor
# 日志分级与断点调试 记录：在状态入口/出口、错误分支与超时点加结构化日志（键=值）。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 3026 示例：帧长 34 B、CRC16=0x6E32、RSSI -41 dBm、退避 2 s、输入约 546 token/输出约 266 token（示例单价折算 USD 0.000483）
sha256sum evidence_D05-new-082.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-082）

```text
# 观测点：HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查
# 假设 1：OTA 分区大小小于新镜像或分区表未更新
# 假设 2：HTTPS 服务器证书/时间校验失败
# 预期日志样例：E (4210) esp_https_ota: HTTP client perform failed, code=0xffff
# 注入/回退：断网 10 s → 采集证据 → 恢复环境
# 判定：从 N-1 升到 N 后重启运行新版本且版本号正确
# 方法要点：在状态入口/出口、错误分支与超时点加结构化日志（键=值）。；编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希。
```

## 风险与证据矩阵（D05-new-082）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「AI 辅助调试——无线 OTA 升级…」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「AI 辅助调试——无线 OTA 升级…」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「AI 辅助调试——无线 OTA 升级…」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「AI 辅助调试——无线 OTA 升级…」核对：在状态入口/出口、错误分支与超时点加结构化日志（键=值）。| 是否满足「在状态入口/出口、错误分支与超时点加结构化日志（键=值）。」 | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D05-new-082） |
| 检查维度 5 | 「AI 辅助调试——无线 OTA 升级…」核对：编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希。| 是否满足「编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希。」 | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D05-new-082） |

## 预算、重试与时间口径（D05-new-082）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 546 token / 输出约 266 token | 按示例单价折算 USD 0.000483；种子 3026 示例：帧长 34 B、CRC16=0x6E32、RSSI -41 dBm、退避 2 s、输入约 546 token/输出约 266 token（示例单价折算 USD 0.000483） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -41 dBm，帧长 34 B，CRC16=0x6E32 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-082 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D05-new-082）

- **误区 1：** 把「OTA 分区大小小于新镜像或分区表未更新」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-082）。纠正：HTTPS 服务器证书/时间校验失败（记录 D05-new-082）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF OTA 升级文档的适用版本/章节需与无线 OTA 升级、签名与回滚匹配（D05-new-082）。纠正：写入后未调用 esp_ota_set_boot_partition 或未确认有效（记录 D05-new-082）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 HTTPS 服务器证书/时间校验失败，必须保留失败输出与 diff（D05-new-082）。纠正：日志级别过低丢失关键错误，或无时间戳/任务名导致无法关联（记录 D05-new-082）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3026 示例：帧长 34 B、CRC16=0x6E32、RSSI -41 dBm、退避 2 s、输入约 546 token/输出约 266 token（示例单价折算 USD 0.000483） 仅作口径说明，上板需仪器与环境记录（D05-new-082）。纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D05-new-082）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-082）。纠正：HTTPS 服务器证书/时间校验失败（记录 D05-new-082）。

## 核对清单（D05-new-082）

- [ ] 在状态入口/出口、错误分支与超时点加结构化日志（键=值）。（D05-new-082）
- [ ] 编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希。（D05-new-082）
- [ ] 用 idf.py monitor / gdb-multiarch / J-Link RTT 实时查看，必要时设置条件断点。（D05-new-082）
- [ ] 把日志、抓包时间线和寄存器快照合并到同一时间轴，标注假设与差异。（D05-new-082）
- [ ] 从 N-1 升到 N 后重启运行新版本且版本号正确（D05-new-082）
- [ ] 断网/断电注入后设备仍能回滚启动（D05-new-082）
- [ ] 已保存 `idf.py partition-table && idf.py partition-table-flash` 的原始输出、退出码与版本/日期（2026-12-16）（D05-new-082）
- [ ] 已核对 ESP-IDF OTA 升级文档的适用版本/章节并标注来源（D05-new-082）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-082）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-082）

## 参考与互链（D05-new-082）

- 配套深化页：[r05-deepen-082-logs-breakpoints-ota-update-handoff.md](r05-deepen-082-logs-breakpoints-ota-update-handoff.md)
- 同模块关联：[r05-098-fault-inject-at-uart.md](r05-098-fault-inject-at-uart.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与访问日期（D05-new-082）

以下来源用于「AI 辅助调试——无线 OTA 升级、签名与回滚×日志分级与断点…」 口径核对（记录 D05-new-082），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-082）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-082）
- ESP-IDF Secure Boot v2 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-082）
- ESP-IDF esp_http_client 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-082）
- ESP-IDF 系统时间文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-082）
- RFC 9110 HTTP 语义：[https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-082）

---

**上一篇**：[最小可复现构建：无线 OTA 升级、签名与回滚场景的操作与验收](./r05-081-min-repro-ota-update.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[无线 OTA 升级、签名与回滚 Core Dump 与回溯分析：证据、命令与回归](./r05-083-core-dump-ota-update.md)
