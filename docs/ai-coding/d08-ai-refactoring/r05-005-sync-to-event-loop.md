---
title: "OTA 升级项目阻塞轮询改造为事件循环指南"
description: "将网络模块的 sleep 轮询改为事件/定时器驱动，降低延迟与功耗；结合无线 OTA 升级、签名与回滚（ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "ota-update", "topic/ota"]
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

# OTA 升级项目阻塞轮询改造为事件循环指南

「OTA 升级项目阻塞轮询改造为事件循环指南」不假设读者已记住手册细节，因此把对象「无线 OTA 升级、签名与回滚」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D08-new-005）。本页按阻塞轮询改造为事件循环组织：验收命令为 `idf.py monitor  # 观察 loop 与 heap`，通过标准为「事件驱动替换后延迟下降」，核验日期 2026-12-16；算例口径种子 8557 示例：帧长 45 B、CRC16=0xA15D、RSSI -72 dBm、退避 4 s、输入约 477 token/输出约 517 token（示例单价折算 USD 0.000763）。

## 事实速查与参数表：OTA 升级项目阻塞轮询改造为事件循环指…（D08-new-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 无线 OTA 升级、签名与回滚 · 记录 D08-new-005 |
| 主题焦点 | 将网络模块的 sleep 轮询改为事件/定时器驱动，降低延迟与功耗；结合无线 OTA 升级、签名与回滚（ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义… · 记录 D08-new-005 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D08-new-005 |
| 寄存器/环境/约束 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… · 记录 D08-new-005 |
| 主验证命令 | `idf.py monitor # 观察 loop 与 heap` · 记录 D08-new-005 |
| 验收指标 | 事件驱动替换后延迟下降 · 记录 D08-new-005 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D08-new-005 |

## 关键字段与命令速查表：OTA 升级项目阻塞轮询改造为事件循环指南（D08-new-005）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D08-new-005） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8557 示例：帧长 45 B、CRC16=0xA15D、RSSI -72 dBm、退避 4 s、输入约 477 token/输出约 517 token（示例单价折算 USD 0.000763） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D08-new-005 的版本、链接与复查周期 |

## 本页事实清单（D08-new-005）

- **事实 1：** 识别所有 sleep/poll 循环与超时点，改为事件组/定时器/select。（D08-new-005）
- **事实 2：** 单一事件循环或明确的任务分工，避免多个任务同时操作同一 socket。（D08-new-005）
- **事实 3：** 超时用单调时钟计算，禁止依赖循环次数估算时间。（D08-new-005）
- **事实 4：** 改造后验证最坏响应延迟与平均电流下降，并保留超时兜底。（D08-new-005）
- **事实 5：** ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D08-new-005）
- **事实 6：** ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D08-new-005）
- **事实 7：** 启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚。（D08-new-005）
- **事实 8：** esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D08-new-005）
- **事实 9：** 将网络模块的 sleep 轮询改为事件/定时器驱动，降低延迟与功耗：本页采用无线 OTA 升级、签名与回滚作为落地对象，示例值均标注条件（D08-new-005）
- **事实 10：** 种子 8557 示例：帧长 45 B、CRC16=0xA15D、RSSI -72 dBm、退避 4 s、输入约 477 token/输出约 517 token（示例单价折算 USD 0.000763）（D08-new-005）

## 问题背景与适用边界：OTA 升级项目阻塞轮询改造为事件循环指…（D08-new-005）

D08-new-005 记录的对象为无线 OTA 升级、签名与回滚，主验证命令 `idf.py monitor  # 观察 loop 与 heap`；本文用阻塞轮询改造为事件循环组织事实、操作与反例，种子 8557 示例：帧长 45 B、CRC16=0xA15D、RSSI -72 dBm、退避 4 s、输入约 477 token/输出约 517 token（示例单价折算 USD 0.000763）。（记录 S8557-7027/1） 把正常与异常现象都转为可判定条目，并保存到无线 OTA 升级、签名与回滚的证据目录；参数 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…。（记录 S8557-7027/2）

把以下内容写入 D08-new-005 的复现记录：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间（S8557-7027）。复核清单第 D08-new-005 项：HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启（编号 S8557-7027）。工作底稿里应保留这一条：典型故障现象：OTA 返回 HTTP 404/证书错误（D08-new-005 / S8557-7027）。

从风险控制角度，典型故障现象：写到 99% 重启后仍运行旧版本；在 D08-new-005 中把它写成失败注入或回归用例（S8557-7027）。另一条可核验信息：日志样例：E (4210) esp_https_ota: HTTP client perform failed, code=0xffff；它决定无线 OTA 升级、签名与回滚的排错顺序与回退点（D08-new-005 / S8557-7027）。记录 D08-new-005/S8557-7027 的示例参数：45 B 帧、0xA15D 校验、-72 dBm、4 s 退避、477/517 token（USD 0.000763）。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「OTA 升级项目阻塞轮询改造为事件循环指南」）。（记录 S8557-7027/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类无线 OTA 升级、签名与回滚故障先读本页清单避免重复踩坑。（记录 S8557-7027/4）

具体到 D08-new-005：日志样例：I (8200) esp_ota_ops: Written 1024/1024 KB。针对阻塞轮询改造为事件循环的落地：识别所有 sleep/poll 循环与超时点，改为事件组/定时器/select。（D08-new-005）；把 D08-new-005 的判定结果写入 S8557-7027。在 D08-new-005 的核查（编号 S8557-7027）中，超时用单调时钟计算，禁止依赖循环次数估算时间。（D08-new-005）。本页 S8557-7027 复算样例：0xA15D（CRC16）、45 B 载荷、-72 dBm、4 s、477/517 token、USD 0.000763，记录于 D08-new-005。

本页 D08-new-005 的讨论边界限定在无线 OTA 升级、签名与回滚：不做无关 refactor，只围绕阻塞轮询改造为事件循环收集可验证证据，种子 8557 示例：帧长 45 B、CRC16=0xA15D、RSSI -72 dBm、退避 4 s、输入约 477 token/输出约 517 token（示例单价折算 USD 0.000763）。（记录 S8557-7027/5） 示例值核对行（D08-new-005 / S8557-7027）：45 B、CRC16=0xA15D、-72 dBm、退避 4 s、token 477/517、费用 USD 0.000763。记录 D08-new-005 的下一步：按 `idf.py monitor  # 观察 loop 与 heap` 复跑并保存输出；若仍失败，把事件丢失导致任务悬挂写成最小反例。（记录 S8557-7027/6）

记录 D08-new-005 的关键前提：ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D08-new-005）；对应 S8557-7027 的证据文件。把上述事实落到无线 OTA 升级、签名与回滚场景：启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚（补充：见「OTA 升级项目阻塞轮询改造为事件循环指南」）。（D08-new-005），最终以 `idf.py monitor  # 观察 loop 与 heap` 输出复核（D08-new-005 / S8557-7027）。将将网络模块的 sleep 轮询改为事件/定时器驱动，降低延迟与功耗：本页采用无线 OTA 升级、签名与回滚作为落地对象，示例值均标注条件（D08-new-005） 列为 D08-new-005 的必填证据（编号 S8557-7027）。

## 操作要点（8 条）（D08-new-005）

1. **范围与完成定义。** 处理「OTA 升级项目阻塞轮询改造为事件循环指南」时先固定完成定义：以 `idf.py monitor  # 观察 loop 与 heap` 复跑并满足「事件驱动替换后延迟下降」，改动范围限定在无线 OTA 升级、签名与回滚，不顺手修改无关模块。记录 D08-new-005：对象无线 OTA 升级、签名与回滚，方法阻塞轮询改造为事件循环，验收命令 `idf.py monitor  # 观察 loop 与 heap`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF OTA 升级文档，噪声日志先裁剪并保留行号。本页输入标识 sync-to-event-loop，来源锚点 ESP-IDF OTA 升级文档，算例/预算种子 8557 示例：帧长 45 B、CRC16=0xA15D、RSSI -72 dBm、退避 4 s、输入约 477 token/输出约 517 token（示例单价折算 USD 0.000763）。
3. **事实参数与口径。** 参数与寄存器以 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED… 为准，写清单位、位宽与条件（如 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…）；涉及写 1 清除/只读位需回读确认。核验口径 D08-new-005：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D08-new-005：先执行 `idf.py monitor  # 观察 loop 与 heap` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D08-new-005）：事件驱动替换后延迟下降；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：事件丢失导致任务悬挂；次级风险：定时器未取消重复触发。两者都应写成反例/失败注入并加入回归集。反例记录（D08-new-005）：事件丢失导致任务悬挂；次级风险定时器未取消重复触发。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D08-new-005）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D08-new-005）：下次重跑 `idf.py monitor  # 观察 loop 与 heap`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D08-new-005）

以下命令按无线 OTA 升级、签名与回滚与阻塞轮询改造为事件循环的路径改写后执行，输出与版本需保存到证据目录（记录 D08-new-005）。

```bash
idf.py monitor  # 观察 loop 与 heap
powermeter/功耗仪记录平均电流
pytest tests/event_loop.py -q
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
# 证据保存与校验：种子 8557 示例：帧长 45 B、CRC16=0xA15D、RSSI -72 dBm、退避 4 s、输入约 477 token/输出约 517 token（示例单价折算 USD 0.000763）
sha256sum evidence_D08-new-005.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D08-new-005）

```json
{
  "topic": "sync-to-event-loop",
  "domain": "ota-update",
  "steps": [
    "标记阻塞点与轮询周期。",
    "引入事件队列/定时器与状态机。"
  ],
  "checks": [
    "事件驱动替换后延迟下降",
    "无忙等 CPU 占用",
    "定时器无泄漏/重复"
  ],
  "source": "ESP-IDF OTA 升级文档",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D08-new-005）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「OTA 升级项目阻塞轮询改造为事件循环指南」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「OTA 升级项目阻塞轮询改造为事件循环指南」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「OTA 升级项目阻塞轮询改造为事件循环指南」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「OTA 升级项目阻塞轮询改造为事件循环指南」核对：事件驱动替换后延迟下降 | 是否满足「事件驱动替换后延迟下降」 | 命令 `idf.py monitor # 观察 loop 与 heap` 输出/日志 | 通过 / 需复核（D08-new-005） |
| 检查维度 5 | 「OTA 升级项目阻塞轮询改造为事件循环指南」核对：无忙等 CPU 占用 | 是否满足「无忙等 CPU 占用」 | 命令 `idf.py monitor # 观察 loop 与 heap` 输出/日志 | 通过 / 需复核（D08-new-005） |

## 预算、重试与时间口径（D08-new-005）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 477 token / 输出约 517 token | 按示例单价折算 USD 0.000763；种子 8557 示例：帧长 45 B、CRC16=0xA15D、RSSI -72 dBm、退避 4 s、输入约 477 token/输出约 517 token（示例单价折算 USD 0.000763） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -72 dBm，帧长 45 B，CRC16=0xA15D | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D08-new-005 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D08-new-005）

- **误区 1：** 把「事件丢失导致任务悬挂」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D08-new-005）。纠正：定时器未取消重复触发（记录 D08-new-005）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF OTA 升级文档的适用版本/章节需与无线 OTA 升级、签名与回滚匹配（D08-new-005）。纠正：队列深度不足丢事件（记录 D08-new-005）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖定时器未取消重复触发，必须保留失败输出与 diff（D08-new-005）。纠正：改造引入复杂锁（记录 D08-new-005）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8557 示例：帧长 45 B、CRC16=0xA15D、RSSI -72 dBm、退避 4 s、输入约 477 token/输出约 517 token（示例单价折算 USD 0.000763） 仅作口径说明，上板需仪器与环境记录（D08-new-005）。纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D08-new-005）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D08-new-005）。纠正：HTTPS 服务器证书/时间校验失败（记录 D08-new-005）。

## 放行检查（D08-new-005）

- [ ] 事件驱动替换后延迟下降（D08-new-005）
- [ ] 无忙等 CPU 占用（D08-new-005）
- [ ] 定时器无泄漏/重复（D08-new-005）
- [ ] 弱网回归通过（D08-new-005）
- [ ] 从 N-1 升到 N 后重启运行新版本且版本号正确（D08-new-005）
- [ ] 断网/断电注入后设备仍能回滚启动（D08-new-005）
- [ ] 已保存 `idf.py monitor # 观察 loop 与 heap` 的原始输出、退出码与版本/日期（2026-12-16）（D08-new-005）
- [ ] 已核对 ESP-IDF OTA 升级文档的适用版本/章节并标注来源（D08-new-005）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D08-new-005）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D08-new-005）

## 相关条目（D08-new-005）

- 配套深化页：[r05-deepen-005-sync-to-event-loop-egress-offline.md](r05-deepen-005-sync-to-event-loop-egress-offline.md)
- 同模块关联：[r05-006-global-state-to-context.md](r05-006-global-state-to-context.md)
- 跨模块阅读 D11：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)
- 跨模块入口（D13）：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)

## 来源与口径核对（D08-new-005）

以下来源用于「OTA 升级项目阻塞轮询改造为事件循环指南」 口径核对（记录 D08-new-005），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-005）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-005）
- ESP-IDF Secure Boot v2 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-005）
- ESP-IDF esp_http_client 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-005）
- ESP-IDF 系统时间文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-005）
- RFC 9110 HTTP 语义：[https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-005）

---

**上一篇**：[专题：BLE 回调与事件驱动重构（LwIP/TCP）](./r05-004-ble-callback-refactor.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全局状态收拢到连接上下文：GNSS/NFC/ESP-NOW 实战](./r05-006-global-state-to-context.md)
