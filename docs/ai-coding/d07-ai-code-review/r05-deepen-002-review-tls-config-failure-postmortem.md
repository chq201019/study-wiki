---
title: "深化：联网任务 HardFault/竞态/栈溢出场景下的TLS 证书校验与 SNI 审查——失败案例复盘"
description: "失败案例复盘：围绕「联网任务 HardFault/竞态/栈溢出场景下的TLS 证书校验与 SNI 审查」补充联网任务 HardFault/竞态/栈溢出场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d07", "AI 辅助代码审查", "rtos-net-crash", "topic/rtos"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d07-ai-code-review/r05-002-review-tls-config.md"
sources:
  - "ESP-IDF Fatal Errors 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Core Dump 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF FreeRTOS 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 看门狗文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "lwIP 2.1.x 官方文档 · https://www.nongnu.org/lwip/2_1_x/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 联网任务 HardFault/竞态/栈溢出场景下的TLS 证书校验与 SNI 审查——失败案例复盘

「深化：联网任务 HardFault/竞态/栈溢出场景下的TLS 证书校验与 SNI 审查——失败案例复盘」不假设读者已记住手册细节，因此把对象「联网任务 HardFault/竞态/栈溢出」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D07-deepen-002）。本页按失败案例复盘组织：验收命令为 `openssl s_client -connect broker.example:8883 -servername brok…`，通过标准为「生产配置 verify required 且有 CA」，核验日期 2026-12-16；算例口径种子 7270 示例：帧长 78 B、CRC16=0xD886、RSSI -50 dBm、退避 1 s、输入约 590 token/输出约 190 token（示例单价折算 USD 0.000405）。

## 场景锚点与输入事实：深化：联网任务 HardFault/竞态…（D07-deepen-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 联网任务 HardFault/竞态/栈溢出 · 记录 D07-deepen-002 |
| 主题焦点 | 失败案例复盘：围绕「联网任务 HardFault/竞态/栈溢出场景下的TLS 证书校验与 SNI 审查」补充联网任务 HardFault/竞态/栈溢出场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D07-deepen-002 |
| 关键参数/锚点 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… · 记录 D07-deepen-002 |
| 寄存器/环境/约束 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… · 记录 D07-deepen-002 |
| 主验证命令 | `openssl s_client -connect broker.example:8883 -servername brok…` · 记录 D07-deepen-002 |
| 验收指标 | 生产配置 verify required 且有 CA · 记录 D07-deepen-002 |
| 适用版本/核验日期 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…；核验日期：2026-12-16 · 记录 D07-deepen-002 |

## 协议参数与错误码速查：深化：联网任务 HardFault/竞态…（D07-deepen-002）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840 (Cortex-M4F, Zephyr)… | 页面对象 RTOS 网络崩溃（D07-deepen-002） |
| 关键参数与范围 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SWD J-Link/ST-Link、UART 日志、RTT、晶振、复位脚、电源纹波、看门狗喂狗点 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py monitor ; espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf ; xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled. ; Core 0 register dump: PC : 0x42012345 PS : 0x00060033 ; Backtrace:… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7270 示例：帧长 78 B、CRC16=0xD886、RSSI -50 dBm、退避 1 s、输入约 590 token/输出约 190 token（示例单价折算 USD 0.000405） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-fatal；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D07-deepen-002 的版本、链接与复查周期 |

## 核验事实列表（D07-deepen-002）

- **事实 1：** 检查是否调用 esp_crt_bundle_attach 或显式 cert_pem，禁止 MBEDTLS_SSL_VERIFY_NONE 进入生产。（D07-deepen-002）
- **事实 2：** 主机名必须与证书 SAN/CN 匹配并发送 SNI；IP 直连需证书含 IP SAN。（D07-deepen-002）
- **事实 3：** TLS 1.3 与 1.2 均可，禁用 SSLv3/TLS1.0/1.1 与空加密套件；本地时间必须在证书有效期内。（D07-deepen-002）
- **事实 4：** 嵌入式在首次 HTTPS 前需 SNTP 同步时间，或使用证书 pinning；失败要返回明确错误码而非静默跳过。（D07-deepen-002）
- **事实 5：** Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D07-deepen-002）
- **事实 6：** Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D07-deepen-002）
- **事实 7：** CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D07-deepen-002）
- **事实 8：** FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark 返回历史最小剩余栈（单位 StackType_t）。（D07-deepen-002）
- **事实 9：** 审查 TLS 客户端证书校验、SNI、时间同步与弱套件禁用：本页采用联网任务 HardFault/竞态/栈溢出作为落地对象，示例值均标注条件（D07-deepen-002）
- **事实 10：** 种子 7270 示例：帧长 78 B、CRC16=0xD886、RSSI -50 dBm、退避 1 s、输入约 590 token/输出约 190 token（示例单价折算 USD 0.000405）（D07-deepen-002）

## 适用场景与风险边界：深化：联网任务 HardFault/竞态…（D07-deepen-002）

把「深化：联网任务 HardFault/竞态/栈溢出场景下的TLS 证书校验与 SNI 审查——失败案例复盘」当作一次可复跑的小工程（D07-deepen-002）：对象联网任务 HardFault/竞态/栈溢出，关键约束任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…，并用失败案例复盘固定变量。（记录 S7270-1797/1） 团队复用时把本页的检查清单和模板放入联网任务 HardFault/竞态/栈溢出的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S7270-1797/2）

检查 D07-deepen-002 时不要漏掉：关闭证书校验导致中间人攻击；把它对应到编号 S7270-1797 的命令输出。对 D07-deepen-002 而言，设备 RTC 未同步导致证书 NotBefore 校验失败，这是后续判定与回归的依据（S7270-1797）。把以下内容写入 D07-deepen-002 的复现记录：生产配置 verify required 且有 CA（S7270-1797）。

结合失败案例复盘，SNI 与 SAN 匹配；若与预期不符，按 S7270-1797 回到原始证据定位（D07-deepen-002）。结合联网任务 HardFault/竞态/栈溢出的现场条件，用 openssl s_client -showcerts -servername 验证服务端链；在 D07-deepen-002 中以 `openssl s_client -connect broker.example:8883 -servername brok…` 复验并登记 S7270-1797。本页 D07-deepen-002 的种子算例（S7270-1797）：帧长 78 B、CRC16=0xD886、RSSI -50 dBm、退避 1 s、输入约 590 token/输出约 190 token（USD 0.000405）。

团队复用时把本页的检查清单和模板放入联网任务 HardFault/竞态/栈溢出的证据包，并在合并前核对权限、脱敏与成本口径（补充：见「深化：联网任务 HardFault/竞态/栈溢出场景下的TLS 证书校验与 SNI 审查——失败案例复盘」）。（记录 S7270-1797/3） 本页 D07-deepen-002 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S7270-1797/4）

本页证据要求写明：检查是否调用 esp_crt_bundle_attach 或显式 cert_pem，禁止 MBEDTLS_SSL_VERIFY_NONE 进入生产。（D07-deepen-002），并据此记录 S7270-1797。从风险控制角度，TLS 1.3 与 1.2 均可，禁用 SSLv3/TLS1.0/1.1 与空加密套件；本地时间必须在证书有效期内（补充：见「深化：联网任务 HardFault/竞态/栈溢出场景下的TLS 证书校验与 SNI 审查——失败案例复盘」）。（D07-deepen-002）；在 D07-deepen-002 中把它写成失败注入或回归用例（S7270-1797）。复核清单第 D07-deepen-002 项：Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D07-deepen-002）（编号 S7270-1797）。编号 S7270-1797（D07-deepen-002）的算例条件：CRC16=0xD886，帧长 78 B，信号 -50 dBm，重试退避 1 s，预算 590+190 token（USD 0.000405）。

阅读「深化：联网任务 HardFault/竞态/栈溢出场景下的TLS 证书校验与 SNI 审查——失败案例复盘」（D07-deepen-002）前先确认任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…，再按失败案例复盘收集证据并运行 `openssl s_client -connect broker.example:8883 -servername brok…`。（记录 S7270-1797/5） 本页 D07-deepen-002 的种子算例（S7270-1797）：帧长 78 B、CRC16=0xD886、RSSI -50 dBm、退避 1 s、输入约 590 token/输出约 190 token（USD 0.000405）。完成后把本页 D07-deepen-002 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S7270-1797/6）

工作底稿里应保留这一条：CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D07-deepen-002）（D07-deepen-002 / S7270-1797）。在执行记录中补充：审查 TLS 客户端证书校验、SNI、时间同步与弱套件禁用：本页采用联网任务 HardFault/竞态/栈溢出作为落地对象，示例值均标注条件（D07-deepen-002），并由 D07-deepen-002 的验收清单核对（S7270-1797）。记录 D07-deepen-002 的关键前提：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程；对应 S7270-1797 的证据文件。

## 核心操作要点（8 条）（D07-deepen-002）

1. **范围与完成定义。** 「深化：联网任务 HardFault/竞态/栈溢出场景下的TLS 证书校验与 SNI 审查——失败案例复盘」的第一约束是边界：对象联网任务 HardFault/竞态/栈溢出，方法失败案例复盘，禁止把示例值当实测，任何范围外优化另立任务。记录 D07-deepen-002：对象联网任务 HardFault/竞态/栈溢出，方法失败案例复盘，验收命令 `openssl s_client -connect broker.example:8883 -servername brok…`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF Fatal Errors 文档，噪声日志先裁剪并保留行号。本页输入标识 review-tls-config-failure-postmortem，来源锚点 ESP-IDF Fatal Errors 文档，算例/预算种子 7270 示例：帧长 78 B、CRC16=0xD886、RSSI -50 dBm、退避 1 s、输入约 590 token/输出约 190 token（示例单价折算 USD 0.000405）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 7270 示例：帧长 78 B、CRC16=0xD886、RSSI -50 dBm、退避 1 s、输入约 590 token/输出约 190 token（示例单价折算 USD 0.000405） 仅用于说明计算口径。核验口径 D07-deepen-002：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…；寄存器/字段 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `openssl s_client -connect broker.example:8883 -servername brok…` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D07-deepen-002：先执行 `openssl s_client -connect broker.example:8883 -servername brok…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖生产配置 verify required 且有 CA 与异常路径；保留 `openssl s_client -connect broker.example:8883 -servername brok…` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D07-deepen-002）：生产配置 verify required 且有 CA；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D07-deepen-002）：关闭证书校验导致中间人攻击；次级风险缺少 SNI 被多域名服务器拒绝。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D07-deepen-002）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D07-deepen-002）：下次重跑 `openssl s_client -connect broker.example:8883 -servername brok…`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D07-deepen-002）

以下命令按联网任务 HardFault/竞态/栈溢出与失败案例复盘的路径改写后执行，输出与版本需保存到证据目录（记录 D07-deepen-002）（补充：见「深化：联网任务 HardFault/竞态/栈溢出场景下的TLS 证书校验与 SNI 审查——失败案例复盘」）。

```bash
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
openssl x509 -in server.crt -noout -dates -subject -ext subjectAltName
idf.py menuconfig  # Component config -> mbedTLS
idf.py monitor
espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf
# 证据保存与校验：种子 7270 示例：帧长 78 B、CRC16=0xD886、RSSI -50 dBm、退避 1 s、输入约 590 token/输出约 190 token（示例单价折算 USD 0.000405）
sha256sum evidence_D07-deepen-002.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D07-deepen-002）

```json
{
  "topic": "review-tls-config",
  "domain": "rtos-net-crash",
  "steps": [
    "检查 sdkconfig/mbedtls 配置与证书加载代码。",
    "用 openssl s_client -showcerts -servername 验证服务端链。"
  ],
  "checks": [
    "生产配置 verify required 且有 CA",
    "SNI 与 SAN 匹配",
    "时间未同步时明确报错"
  ],
  "source": "ESP-IDF Fatal Errors 文档",
  "verified_at": "2026-12-16"
}
```

## 判定矩阵与证据（D07-deepen-002）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：联网任务 HardFault/竞态…」核对：HardFault 随机出现 | 空指针/野指针/栈溢出/中断优先级违规 | CFSR/HFSR + addr2line + coredump | PC/LR 定位到具体函数且修复后复现 0 次 |
| 检查维度 2 | 「深化：联网任务 HardFault/竞态…」核对：任务卡死但 WDT 未触发 | 未订阅看门狗或喂狗点错误 | esp_task_wdt 状态 + 任务列表 | 阻塞任务超时触发 TWDT 并打印任务名 |
| 检查维度 3 | 「深化：联网任务 HardFault/竞态…」核对：栈溢出 | 任务栈过小或大数组在栈上 | uxTaskGetStackHighWaterMark + 栈溢出 hook | 所有任务水线 ≥25% 栈大小 |
| 检查维度 4 | 「深化：联网任务 HardFault/竞态…」核对：生产配置 verify required 且有 CA | 是否满足「生产配置 verify required 且有 CA」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D07-deepen-002） |
| 检查维度 5 | 「深化：联网任务 HardFault/竞态…」核对：SNI 与 SAN 匹配 | 是否满足「SNI 与 SAN 匹配」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D07-deepen-002） |

## 时间窗口与预算（D07-deepen-002）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 590 token / 输出约 190 token | 按示例单价折算 USD 0.000405；种子 7270 示例：帧长 78 B、CRC16=0xD886、RSSI -50 dBm、退避 1 s、输入约 590 token/输出约 190 token（示例单价折算 USD 0.000405） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -50 dBm，帧长 78 B，CRC16=0xD886 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D07-deepen-002 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D07-deepen-002）

- **误区 1：** 把「关闭证书校验导致中间人攻击」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D07-deepen-002）。纠正：缺少 SNI 被多域名服务器拒绝（记录 D07-deepen-002）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Fatal Errors 文档的适用版本/章节需与联网任务 HardFault/竞态/栈溢出匹配（D07-deepen-002）。纠正：设备 RTC 未同步导致证书 NotBefore 校验失败（记录 D07-deepen-002）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖缺少 SNI 被多域名服务器拒绝，必须保留失败输出与 diff（D07-deepen-002）。纠正：私钥/口令硬编码进源码与日志（记录 D07-deepen-002）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7270 示例：帧长 78 B、CRC16=0xD886、RSSI -50 dBm、退避 1 s、输入约 590 token/输出约 190 token（示例单价折算 USD 0.000405） 仅作口径说明，上板需仪器与环境记录（D07-deepen-002）。纠正：网络回调中阻塞/递归导致栈溢出（记录 D07-deepen-002）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D07-deepen-002）。纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D07-deepen-002）。

## 放行检查（D07-deepen-002）

- [ ] 生产配置 verify required 且有 CA（D07-deepen-002）
- [ ] SNI 与 SAN 匹配（D07-deepen-002）
- [ ] 时间未同步时明确报错（D07-deepen-002）
- [ ] 证书过期测试用例通过（D07-deepen-002）
- [ ] 24 h 压力测试 0 HardFault（D07-deepen-002）
- [ ] 所有任务水线 ≥25%（D07-deepen-002）
- [ ] 已保存 `openssl s_client -connect broker.example:8883 -servername brok…` 的原始输出、退出码与版本/日期（2026-12-16…（D07-deepen-002）
- [ ] 已核对 ESP-IDF Fatal Errors 文档的适用版本/章节并标注来源（D07-deepen-002）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D07-deepen-002）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D07-deepen-002）

## 延伸阅读（D07-deepen-002）

- 基础页：[r05-002-review-tls-config.md](r05-002-review-tls-config.md)
- 同模块关联：[r05-deepen-003-review-ble-lifecycle-weaknet-stress.md](r05-deepen-003-review-ble-lifecycle-weaknet-stress.md)
- 跨模块阅读 D10：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)

## 来源与口径核对（D07-deepen-002）

以下来源用于「深化：联网任务 HardFault/竞态/栈溢出场景下的TLS…」 口径核对（记录 D07-deepen-002），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Fatal Errors 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-002）
- ESP-IDF Core Dump 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-002）
- ESP-IDF FreeRTOS 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-002）
- ESP-IDF 看门狗文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-002）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-002）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-002）

---

**上一篇**：[MQTT QoS/遗嘱/重连代码审查：以太网 PHY 实战——跨工具同任务对照](./r05-deepen-001-review-mqtt-qos-cross-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BLE GATT 连接生命周期与并发审查——面向BLE GATT的操作与验收——弱网与并发](./r05-deepen-003-review-ble-lifecycle-weaknet-stress.md)
