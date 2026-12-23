---
title: "深化：无线 OTA 升级、签名与回滚寄存器/配置差异对比：证据、命令与回归——版本升级回归"
description: "版本升级回归：围绕「无线 OTA 升级、签名与回滚寄存器/配置差异对比：证据、命令与回归」补充无线 OTA 升级、签名与回滚的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "ota-update", "topic/ota"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-089-register-diff-ota-update.md"
sources:
  - "ESP-IDF OTA 升级文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 分区表文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Secure Boot v2 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_http_client 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 系统时间文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9110 HTTP 语义 · https://www.rfc-editor.org/rfc/rfc9110.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 无线 OTA 升级、签名与回滚寄存器/配置差异对比：证据、命令与回归——版本升级回归

「深化：无线 OTA 升级、签名与回滚寄存器/配置差异对比：证据、命令与回归——版本升级回归」不假设读者已记住手册细节，因此把对象「无线 OTA 升级、签名与回滚」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-089）。本页按寄存器/配置差异对比组织：验收命令为 `idf.py partition-table && idf.py partition-table-flash`，通过标准为「保存正常与异常场景下的完整寄存器/配置 dump 及时间点（补充：见「深化：无线 OTA 升级、签名与回滚寄存器/配置差异对比：证据、命令与回归——版本升级回归」）。」，核验日期 2026-12-16；算例口径种子 3718 示例：帧长 126 B、CRC16=0x60A6、RSSI -73 dBm、退避 8 s、输入约 1238 token/输出约 478 token（示例单价折算 USD 0.000945）。

## 事实与参数锚点：深化：无线 OTA 升级、签名与回滚…（D05-deepen-089）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 无线 OTA 升级、签名与回滚 · 记录 D05-deepen-089 |
| 主题焦点 | 版本升级回归：围绕「无线 OTA 升级、签名与回滚寄存器/配置差异对比：证据、命令与回归」补充无线 OTA 升级、签名与回滚的失败假设复盘、跨工具对照、弱网/并发注入与回归证据 · 记录 D05-deepen-089 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D05-deepen-089 |
| 寄存器/环境/约束 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… · 记录 D05-deepen-089 |
| 主验证命令 | `idf.py partition-table && idf.py partition-table-flash` · 记录 D05-deepen-089 |
| 验收指标 | 保存正常与异常场景下的完整寄存器/配置 dump 及时间点。· 记录 D05-deepen-089 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D05-deepen-089 |

## 参数、时序与日志速查：深化：无线 OTA 升级、签名与回滚寄存器…（D05-deepen-089）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D05-deepen-089） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3718 示例：帧长 126 B、CRC16=0x60A6、RSSI -73 dBm、退避 8 s、输入约 1238 token/输出约 478 token（示例单价折算 USD 0.000945） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-089 的版本、链接与复查周期 |

## 数据与来源事实（D05-deepen-089）

- **事实 1：** ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D05-deepen-089）
- **事实 2：** ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D05-deepen-089）
- **事实 3：** 启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚。（D05-deepen-089）
- **事实 4：** esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D05-deepen-089）
- **事实 5：** OTA 前应通过 esp_ota_get_next_update_partition 获取非活动分区，并确认分区大小 ≥ 新镜像大小。（D05-deepen-089）
- **事实 6：** 寄存器检查需记录芯片型号、SDK 版本、地址、复位值、当前值与读写属性。（D05-deepen-089）
- **事实 7：** 只读/写 1 清除（W1C）/自清除位不能按普通读写理解，写回读值可能误清中断。（D05-deepen-089）
- **事实 8：** 对比两份配置（正常 vs 异常）时按功能块分组：射频、时钟、GPIO、DMA、协议栈选项。（D05-deepen-089）
- **事实 9：** 读回寄存器后要回读确认，特别是间接寻址/页切换寄存器（如 SPI 屏、射频芯片 bank）。（D05-deepen-089）
- **事实 10：** 种子 3718 示例：帧长 126 B、CRC16=0x60A6、RSSI -73 dBm、退避 8 s、输入约 1238 token/输出约 478 token（示例单价折算 USD 0.000945）（D05-deepen-089）

## 对象拆解与边界：深化：无线 OTA 升级、签名与回滚…（D05-deepen-089）

阅读「深化：无线 OTA 升级、签名与回滚寄存器/配置差异对比：证据、命令与回归——版本升级回归」（D05-deepen-089）前先确认 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…，再按寄存器/配置差异对比收集证据并运行 `idf.py partition-table && idf.py partition-table-flash`。（记录 S3718-2567/1） 把正常与异常现象都转为可判定条目，并保存到无线 OTA 升级、签名与回滚的证据目录；参数 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…。（记录 S3718-2567/2）

复核清单第 D05-deepen-089 项：写入后未调用 esp_ota_set_boot_partition 或未确认有效（编号 S3718-2567）。复核 D05-deepen-089 时逐字确认：保存正常与异常场景下的完整寄存器/配置 dump 及时间点（S3718-2567）。工作底稿里应保留这一条：对照数据手册/参考手册确认复位值、位域与副作用（D05-deepen-089 / S3718-2567）（补充：见「深化：无线 OTA 升级、签名与回滚寄存器/配置差异对比：证据、命令与回归——版本升级回归」）。

在执行记录中补充：修改单个字段验证因果关系并回读确认，并由 D05-deepen-089 的验收清单核对（S3718-2567）。结合无线 OTA 升级、签名与回滚的现场条件，ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D05-deepen-089）；在 D05-deepen-089 中以 `idf.py partition-table && idf.py partition-table-flash` 复验并登记 S3718-2567。示例值核对行（D05-deepen-089 / S3718-2567）：126 B、CRC16=0x60A6、-73 dBm、退避 8 s、token 1238/478、费用 USD 0.000945。

操作时先读 ESP-IDF OTA 升级文档的版本与章节，再对照本地 `idf.py partition-table && idf.py partition-table-flash` 输出；若结果不符，回到 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED… 检查配置差异（补充：见「深化：无线 OTA 升级、签名与回滚寄存器/配置差异对比：证据、命令与回归——版本升级回归」）。（记录 S3718-2567/3） 本页 D05-deepen-089 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S3718-2567/4）

对 D05-deepen-089 而言，esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D05-deepen-089），这是后续判定与回归的依据（S3718-2567）。从无线 OTA 升级、签名与回滚的观测点出发，寄存器检查需记录芯片型号、SDK 版本、地址、复位值、当前值与读写属性。（D05-deepen-089）；D05-deepen-089 的复跑结果记入 S3718-2567。在 D05-deepen-089 的核查（编号 S3718-2567）中，对比两份配置（正常 vs 异常）时按功能块分组：射频、时钟、GPIO、DMA、协议栈选项。（D05-deepen-089）。对 D05-deepen-089 的预算口径（S3718-2567）：输入 1238 token、输出 478 token、折算 USD 0.000945；伴随 0x60A6/126 B/-73 dBm/8 s 的复算参数。

面向无线 OTA 升级、签名与回滚的「深化：无线 OTA 升级、签名与回滚寄存器/配置差异对比：证据、命令与回归——版本升级回归」（D05-deepen-089）：先列寄存器/配置差异对比的输入/输出与判定阈值，再运行 `idf.py partition-table && idf.py partition-table-flash` 对照结果。（记录 S3718-2567/5） 本页 S3718-2567 复算样例：0x60A6（CRC16）、126 B 载荷、-73 dBm、8 s、1238/478 token、USD 0.000945，记录于 D05-deepen-089。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「深化：无线 OTA 升级、签名与回滚寄存器/配置差异对比：证据、命令与回归——版本升级回归」）。（记录 S3718-2567/6）

现场记录要点：种子 3718 示例：帧长 126 B、CRC16=0x60A6、RSSI -73 dBm、退避 8 s、输入约 1238 token/输出约 478 token（示例单价折算 USD 0.000945）（D05-deepen-089）；填写时附上 D05-deepen-089 与编号 S3718-2567。面向无线 OTA 升级、签名与回滚，esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认；CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE；若偏差超阈值，按 D05-deepen-089 的步骤回退（S3718-2567）。在 D05-deepen-089 的核查（编号 S3718-2567）中，HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查。

## 操作要点（8 条）（D05-deepen-089）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `idf.py partition-table && idf.py partition-table-flash` 的退出码/摘要，再决定是否修改配置或代码。记录 D05-deepen-089：对象无线 OTA 升级、签名与回滚，方法寄存器/配置差异对比，验收命令 `idf.py partition-table && idf.py partition-table-flash`。
2. **输入证据与上下文。** 把 ESP-IDF OTA 升级文档的适用版本、章节与本地 `idf.py partition-table && idf.py partition-table-flash` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 register-diff-ota-update-upgrade-regression，来源锚点 ESP-IDF OTA 升级文档，算例/预算种子 3718 示例：帧长 126 B、CRC16=0x60A6、RSSI -73 dBm、退避 8 s、输入约 1238 token/输出约 478 token（示例单价折算 USD 0.000945）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 3718 示例：帧长 126 B、CRC16=0x60A6、RSSI -73 dBm、退避 8 s、输入约 1238 token/输出约 478 token（示例单价折算 USD 0.000945） 仅用于说明计算口径。核验口径 D05-deepen-089：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `idf.py partition-table && idf.py partition-table-flash` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D05-deepen-089：先执行 `idf.py partition-table && idf.py partition-table-flash` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D05-deepen-089）：保存正常与异常场景下的完整寄存器/配置 dump 及时间点。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：OTA 分区大小小于新镜像或分区表未更新；次级风险：HTTPS 服务器证书/时间校验失败。两者都应写成反例/失败注入并加入回归集。反例记录（D05-deepen-089）：OTA 分区大小小于新镜像或分区表未更新；次级风险 HTTPS 服务器证书/时间校验失败。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 3718 示例：帧长 126 B、CRC16=0x60A6、RSSI -73 dBm、退避 8 s、输入约 1238 token/输出约 478 token（示例单价折算 USD 0.000945） 记录。边界记录（D05-deepen-089）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `idf.py partition-table && idf.py partition-table-flash` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D05-deepen-089）：下次重跑 `idf.py partition-table && idf.py partition-table-flash`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D05-deepen-089）

以下命令按无线 OTA 升级、签名与回滚与寄存器/配置差异对比的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-089）（补充：见「深化：无线 OTA 升级、签名与回滚寄存器/配置差异对比：证据、命令与回归——版本升级回归」）。

```bash
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
openssl dgst -sha256 build/app.bin
python3 -m esptool --chip esp32s3 -p /dev/ttyUSB0 flash_id
idf.py -p /dev/ttyUSB0 monitor
# 寄存器/配置差异对比 记录：保存正常与异常场景下的完整寄存器/配置 dump 及时间点。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 3718 示例：帧长 126 B、CRC16=0x60A6、RSSI -73 dBm、退避 8 s、输入约 1238 token/输出约 478 token（示例单价折算 USD 0.000945）
sha256sum evidence_D05-deepen-089.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-089）

```text
# 观测点：HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查
# 假设 1：OTA 分区大小小于新镜像或分区表未更新
# 假设 2：HTTPS 服务器证书/时间校验失败
# 预期日志样例：E (4210) esp_https_ota: HTTP client perform failed, code=0xffff
# 注入/回退：断网 10 s → 采集证据 → 恢复环境
# 判定：从 N-1 升到 N 后重启运行新版本且版本号正确
# 方法要点：保存正常与异常场景下的完整寄存器/配置 dump 及时间点。；按模块分组 diff，标注地址、字段、期望值与实际值。
```

## 风险与证据矩阵（D05-deepen-089）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：无线 OTA 升级、签名与回滚寄存器…」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「深化：无线 OTA 升级、签名与回滚寄存器…」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「深化：无线 OTA 升级、签名与回滚寄存器…」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「深化：无线 OTA 升级、签名与回滚寄存器…」核对：保存正常与异常场景下的完整寄存器/配置 dump 及时间点。| 是否满足「保存正常与异常场景下的完整寄存器/配置 dump 及时间点。」 | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D05-deepen-089） |
| 检查维度 5 | 「深化：无线 OTA 升级、签名与回滚寄存器…」核对：按模块分组 diff，标注地址、字段、期望值与实际值。| 是否满足「按模块分组 diff，标注地址、字段、期望值与实际值。」 | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D05-deepen-089） |

## 资源与成本口径（D05-deepen-089）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1238 token / 输出约 478 token | 按示例单价折算 USD 0.000945；种子 3718 示例：帧长 126 B、CRC16=0x60A6、RSSI -73 dBm、退避 8 s、输入约 1238 token/输出约 478 token（示例单价折算 USD 0.000945） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -73 dBm，帧长 126 B，CRC16=0x60A6 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-089 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D05-deepen-089）

- **误区 1：** 把「OTA 分区大小小于新镜像或分区表未更新」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-089）。纠正：HTTPS 服务器证书/时间校验失败（记录 D05-deepen-089）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF OTA 升级文档的适用版本/章节需与无线 OTA 升级、签名与回滚匹配（D05-deepen-089）。纠正：写入后未调用 esp_ota_set_boot_partition 或未确认有效（记录 D05-deepen-089）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 HTTPS 服务器证书/时间校验失败，必须保留失败输出与 diff（D05-deepen-089）。纠正：页切换寄存器未切页读错地址；未区分复位值与运行值；写 1 清除位误操作（记录 D05-deepen-089）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3718 示例：帧长 126 B、CRC16=0x60A6、RSSI -73 dBm、退避 8 s、输入约 1238 token/输出约 478 token（示例单价折算 USD 0.000945） 仅作口径说明，上板需仪器与环境记录（D05-deepen-089）。纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D05-deepen-089）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-089）。纠正：HTTPS 服务器证书/时间校验失败（记录 D05-deepen-089）。

## 放行检查（D05-deepen-089）

- [ ] 保存正常与异常场景下的完整寄存器/配置 dump 及时间点。（D05-deepen-089）
- [ ] 按模块分组 diff，标注地址、字段、期望值与实际值。（D05-deepen-089）
- [ ] 对照数据手册/参考手册确认复位值、位域与副作用。（D05-deepen-089）
- [ ] 修改单个字段验证因果关系并回读确认。（D05-deepen-089）
- [ ] 从 N-1 升到 N 后重启运行新版本且版本号正确（D05-deepen-089）
- [ ] 断网/断电注入后设备仍能回滚启动（D05-deepen-089）
- [ ] 已保存 `idf.py partition-table && idf.py partition-table-flash` 的原始输出、退出码与版本/日期（2026-12-16）（D05-deepen-089）
- [ ] 已核对 ESP-IDF OTA 升级文档的适用版本/章节并标注来源（D05-deepen-089）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-089）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-089）

## 相关页面（D05-deepen-089）

- 基础页：[r05-089-register-diff-ota-update.md](r05-089-register-diff-ota-update.md)
- 同模块关联：[r05-deepen-023-core-dump-mqtt-tls-egress-offline.md](r05-deepen-023-core-dump-mqtt-tls-egress-offline.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与口径核对（D05-deepen-089）

以下来源用于「深化：无线 OTA 升级、签名与回滚寄存器/配置差异对比：证据…」 口径核对（记录 D05-deepen-089），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-089）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-089）
- ESP-IDF Secure Boot v2 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-089）
- ESP-IDF esp_http_client 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-089）
- ESP-IDF 系统时间文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-089）
- RFC 9110 HTTP 语义：[https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-089）

---

**上一篇**：[AI 辅助调试——无线 OTA 升级、签名与回滚×故障注入与边界复现——审计证据、合规与许](./r05-deepen-088-fault-inject-ota-update-audit-license.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[面向OTA 升级的修复验证与回归防复发全流程——跨工具同任务对照](./r05-deepen-090-fix-regression-ota-update-cross-tool.md)
