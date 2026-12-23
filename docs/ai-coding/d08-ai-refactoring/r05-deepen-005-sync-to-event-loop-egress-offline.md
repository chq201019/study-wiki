---
title: "深化：OTA 升级项目阻塞轮询改造为事件循环指南——网络出口、代理与离线回退"
description: "网络出口、代理与离线回退：围绕「OTA 升级项目阻塞轮询改造为事件循环指南」补充无线 OTA 升级、签名与回滚场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "ota-update", "topic/ota"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d08-ai-refactoring/r05-005-sync-to-event-loop.md"
sources:
  - "ESP-IDF OTA 升级文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 分区表文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Secure Boot v2 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_http_client 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 系统时间文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9110 HTTP 语义 · https://www.rfc-editor.org/rfc/rfc9110.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# OTA 升级项目阻塞轮询改造为事件循环指南——网络出口、代理与离线回退

「深化：OTA 升级项目阻塞轮询改造为事件循环指南——网络出口、代理与离线回退」不假设读者已记住手册细节，因此把对象「无线 OTA 升级、签名与回滚」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D08-deepen-005）。本页按网络出口、代理与离线回退组织：验收命令为 `idf.py monitor  # 观察 loop 与 heap`，通过标准为「事件驱动替换后延迟下降」，核验日期 2026-12-16；算例口径种子 8570 示例：帧长 58 B、CRC16=0xCF5A、RSSI -85 dBm、退避 1 s、输入约 490 token/输出约 530 token（示例单价折算 USD 0.000783）。

## 工程锚点表：深化：OTA 升级项目阻塞轮询改造为事件…（D08-deepen-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 无线 OTA 升级、签名与回滚 · 记录 D08-deepen-005 |
| 主题焦点 | 网络出口、代理与离线回退：围绕「OTA 升级项目阻塞轮询改造为事件循环指南」补充无线 OTA 升级、签名与回滚场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D08-deepen-005 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D08-deepen-005 |
| 寄存器/环境/约束 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… · 记录 D08-deepen-005 |
| 主验证命令 | `idf.py monitor # 观察 loop 与 heap` · 记录 D08-deepen-005 |
| 验收指标 | 事件驱动替换后延迟下降 · 记录 D08-deepen-005 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D08-deepen-005 |

## 现场速查卡：深化：OTA 升级项目阻塞轮询改造为事件循环…（D08-deepen-005）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D08-deepen-005） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8570 示例：帧长 58 B、CRC16=0xCF5A、RSSI -85 dBm、退避 1 s、输入约 490 token/输出约 530 token（示例单价折算 USD 0.000783） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D08-deepen-005 的版本、链接与复查周期 |

## 可核验事实清单（D08-deepen-005）

- **事实 1：** 识别所有 sleep/poll 循环与超时点，改为事件组/定时器/select。（D08-deepen-005）
- **事实 2：** 单一事件循环或明确的任务分工，避免多个任务同时操作同一 socket。（D08-deepen-005）
- **事实 3：** 超时用单调时钟计算，禁止依赖循环次数估算时间。（D08-deepen-005）
- **事实 4：** 改造后验证最坏响应延迟与平均电流下降，并保留超时兜底。（D08-deepen-005）
- **事实 5：** ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D08-deepen-005）
- **事实 6：** ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D08-deepen-005）
- **事实 7：** 启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚。（D08-deepen-005）
- **事实 8：** esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D08-deepen-005）
- **事实 9：** 将网络模块的 sleep 轮询改为事件/定时器驱动，降低延迟与功耗：本页采用无线 OTA 升级、签名与回滚作为落地对象，示例值均标注条件（D08-deepen-005）
- **事实 10：** 种子 8570 示例：帧长 58 B、CRC16=0xCF5A、RSSI -85 dBm、退避 1 s、输入约 490 token/输出约 530 token（示例单价折算 USD 0.000783）（D08-deepen-005）

## 场景拆解与适用边界：深化：OTA 升级项目阻塞轮询改造为事件…（D08-deepen-005）

本页 D08-deepen-005 处理「深化：OTA 升级项目阻塞轮询改造为事件循环指南——网络出口、代理与离线回退」，对象锁定为无线 OTA 升级、签名与回滚，方法以网络出口、代理与离线回退为主线，先固定种子 8570 示例：帧长 58 B、CRC16=0xCF5A、RSSI -85 dBm、退避 1 s、输入约 490 token/输出约 530 token（示例单价折算 USD 0.000783）。（记录 S8570-3863/1） 团队复用时把本页的检查清单和模板放入无线 OTA 升级、签名与回滚的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S8570-3863/2）

复核清单第 D08-deepen-005 项：超时用单调时钟计算，禁止依赖循环次数估算时间。（D08-deepen-005）（编号 S8570-3863）。把以下内容写入 D08-deepen-005 的复现记录：ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D08-deepen-005）（S8570-3863）。本页证据要求写明：启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚（补充：见「深化：OTA 升级项目阻塞轮询改造为事件循环指南——网络出口、代理与离线回退」）。（D08-deepen-005），并据此记录 S8570-3863。

面向无线 OTA 升级、签名与回滚的交叉验证：esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D08-deepen-005），与 S8570-3863 对应的日志/抓包时间窗一并归档（D08-deepen-005）。把上述事实落到无线 OTA 升级、签名与回滚场景：种子 8570 示例：帧长 58 B、CRC16=0xCF5A、RSSI -85 dBm、退避 1 s、输入约 490 token/输出约 530 token（示例单价折算 USD 0.000783）（D08-deepen-005），最终以 `idf.py monitor  # 观察 loop 与 heap` 输出复核（D08-deepen-005 / S8570-3863）。对 D08-deepen-005 的预算口径（S8570-3863）：输入 490 token、输出 530 token、折算 USD 0.000783；伴随 0xCF5A/58 B/-85 dBm/1 s 的复算参数。

执行顺序采用单变量：先记录基线 `idf.py monitor  # 观察 loop 与 heap`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录（补充：见「深化：OTA 升级项目阻塞轮询改造为事件循环指南——网络出口、代理与离线回退」）。（记录 S8570-3863/3） 本页 D08-deepen-005 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S8570-3863/4）

工作底稿里应保留这一条：esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认；CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE（D08-deepen-005 / S8570-3863）（补充：见「深化：OTA 升级项目阻塞轮询改造为事件循环指南——网络出口、代理与离线回退」）。在无线 OTA 升级、签名与回滚任务里，HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查，随后用 D08-deepen-005/S8570-3863 的记录对照预期。检查 D08-deepen-005 时不要漏掉：典型故障现象：写到 99% 重启后仍运行旧版本；把它对应到编号 S8570-3863 的命令输出。本页 S8570-3863 复算样例：0xCF5A（CRC16）、58 B 载荷、-85 dBm、1 s、490/530 token、USD 0.000783，记录于 D08-deepen-005。

「深化：OTA 升级项目阻塞轮询改造为事件循环指南——网络出口、代理与离线回退」（D08-deepen-005）不假设读者记住手册细节，先把无线 OTA 升级、签名与回滚的寄存器/协议字段与网络出口、代理与离线回退的观测点放到同一证据目录。（记录 S8570-3863/5） 本页 S8570-3863 复算样例：0xCF5A（CRC16）、58 B 载荷、-85 dBm、1 s、490/530 token、USD 0.000783，记录于 D08-deepen-005。归档时保留成功路径、失败尝试与最终 diff；下次遇到同类无线 OTA 升级、签名与回滚故障先读本页清单避免重复踩坑（补充：见「深化：OTA 升级项目阻塞轮询改造为事件循环指南——网络出口、代理与离线回退」）。（记录 S8570-3863/6）

本页证据要求写明：日志样例：E (4210) esp_https_ota: HTTP client perform failed, code=0xffff，并据此记录 S8570-3863。另一条可核验信息：日志样例：I (8200) esp_ota_ops: Written 1024/1024 KB；它决定无线 OTA 升级、签名与回滚的排错顺序与回退点（D08-deepen-005 / S8570-3863）。在 D08-deepen-005 的核查（编号 S8570-3863）中，识别所有 sleep/poll 循环与超时点，改为事件组/定时器/select。（D08-deepen-005）。

## 操作要点（8 条）（D08-deepen-005）

1. **范围与完成定义。** 处理「深化：OTA 升级项目阻塞轮询改造为事件循环指南——网络出口、代理与离线回退」时先固定完成定义：以 `idf.py monitor  # 观察 loop 与 heap` 复跑并满足「事件驱动替换后延迟下降」，改动范围限定在无线 OTA 升级、签名与回滚，不顺手修改无关模块。记录 D08-deepen-005：对象无线 OTA 升级、签名与回滚，方法网络出口、代理与离线回退，验收命令 `idf.py monitor  # 观察 loop 与 heap`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 sync-to-event-loop-egress-offline，来源锚点 ESP-IDF OTA 升级文档，算例/预算种子 8570 示例：帧长 58 B、CRC16=0xCF5A、RSSI -85 dBm、退避 1 s、输入约 490 token/输出约 530 token（示例单价折算 USD 0.000783）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF OTA 升级文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D08-deepen-005：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D08-deepen-005：先执行 `idf.py monitor  # 观察 loop 与 heap` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D08-deepen-005）：事件驱动替换后延迟下降；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：事件丢失导致任务悬挂；次级风险：定时器未取消重复触发。两者都应写成反例/失败注入并加入回归集。反例记录（D08-deepen-005）：事件丢失导致任务悬挂；次级风险定时器未取消重复触发。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D08-deepen-005）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `idf.py monitor  # 观察 loop 与 heap` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D08-deepen-005）：下次重跑 `idf.py monitor  # 观察 loop 与 heap`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D08-deepen-005）

以下命令按无线 OTA 升级、签名与回滚与网络出口、代理与离线回退的路径改写后执行，输出与版本需保存到证据目录（记录 D08-deepen-005）（补充：见「深化：OTA 升级项目阻塞轮询改造为事件循环指南——网络出口、代理与离线回退」）。

```bash
idf.py monitor  # 观察 loop 与 heap
powermeter/功耗仪记录平均电流
pytest tests/event_loop.py -q
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
# 证据保存与校验：种子 8570 示例：帧长 58 B、CRC16=0xCF5A、RSSI -85 dBm、退避 1 s、输入约 490 token/输出约 530 token（示例单价折算 USD 0.000783）
sha256sum evidence_D08-deepen-005.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D08-deepen-005）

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

## 核对、判定与证据矩阵（D08-deepen-005）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：OTA 升级项目阻塞轮询改造为事件循环指南——…」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「深化：OTA 升级项目阻塞轮询改造为事件循环指南——…」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「深化：OTA 升级项目阻塞轮询改造为事件循环指南——…」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「深化：OTA 升级项目阻塞轮询改造为事件循环指南——…」核对：事件驱动替换后延迟下降 | 是否满足「事件驱动替换后延迟下降」 | 命令 `idf.py monitor # 观察 loop 与 heap` 输出/日志 | 通过 / 需复核（D08-deepen-005） |
| 检查维度 5 | 「深化：OTA 升级项目阻塞轮询改造为事件循环指南——…」核对：无忙等 CPU 占用 | 是否满足「无忙等 CPU 占用」 | 命令 `idf.py monitor # 观察 loop 与 heap` 输出/日志 | 通过 / 需复核（D08-deepen-005） |

## 成本与时间口径（D08-deepen-005）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 490 token / 输出约 530 token | 按示例单价折算 USD 0.000783；种子 8570 示例：帧长 58 B、CRC16=0xCF5A、RSSI -85 dBm、退避 1 s、输入约 490 token/输出约 530 token（示例单价折算 USD 0.000783） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -85 dBm，帧长 58 B，CRC16=0xCF5A | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D08-deepen-005 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D08-deepen-005）

- **误区 1：** 把「事件丢失导致任务悬挂」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D08-deepen-005）。纠正：定时器未取消重复触发（记录 D08-deepen-005）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF OTA 升级文档的适用版本/章节需与无线 OTA 升级、签名与回滚匹配（D08-deepen-005）。纠正：队列深度不足丢事件（记录 D08-deepen-005）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖定时器未取消重复触发，必须保留失败输出与 diff（D08-deepen-005）。纠正：改造引入复杂锁（记录 D08-deepen-005）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8570 示例：帧长 58 B、CRC16=0xCF5A、RSSI -85 dBm、退避 1 s、输入约 490 token/输出约 530 token（示例单价折算 USD 0.000783） 仅作口径说明，上板需仪器与环境记录（D08-deepen-005）。纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D08-deepen-005）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D08-deepen-005）。纠正：HTTPS 服务器证书/时间校验失败（记录 D08-deepen-005）。

## 交付前自查（D08-deepen-005）

- [ ] 事件驱动替换后延迟下降（D08-deepen-005）
- [ ] 无忙等 CPU 占用（D08-deepen-005）
- [ ] 定时器无泄漏/重复（D08-deepen-005）
- [ ] 弱网回归通过（D08-deepen-005）
- [ ] 从 N-1 升到 N 后重启运行新版本且版本号正确（D08-deepen-005）
- [ ] 断网/断电注入后设备仍能回滚启动（D08-deepen-005）
- [ ] 已保存 `idf.py monitor # 观察 loop 与 heap` 的原始输出、退出码与版本/日期（2026-12-16）（D08-deepen-005）
- [ ] 已核对 ESP-IDF OTA 升级文档的适用版本/章节并标注来源（D08-deepen-005）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D08-deepen-005）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D08-deepen-005）

## 相关条目（D08-deepen-005）

- 基础页：[r05-005-sync-to-event-loop.md](r05-005-sync-to-event-loop.md)
- 同模块关联：[r05-deepen-007-hal-abstraction-mcp-perm.md](r05-deepen-007-hal-abstraction-mcp-perm.md)
- 跨模块阅读 D11：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)
- 跨模块入口（D13）：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)

## 来源与访问日期（D08-deepen-005）

以下来源用于「深化：OTA 升级项目阻塞轮询改造为事件循环指南——网络出口…」 口径核对（记录 D08-deepen-005），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-005）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-005）
- ESP-IDF Secure Boot v2 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-005）
- ESP-IDF esp_http_client 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-005）
- ESP-IDF 系统时间文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-005）
- RFC 9110 HTTP 语义：[https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-005）

---

**上一篇**：[专题：BLE 回调与事件驱动重构（LwIP/TCP）——团队交接与知识沉淀](./r05-deepen-004-ble-callback-refactor-handoff.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全局状态收拢到连接上下文：GNSS/NFC/ESP-NOW 实战——抓包/串口命令](./r05-deepen-006-global-state-to-context-capture-perm.md)
