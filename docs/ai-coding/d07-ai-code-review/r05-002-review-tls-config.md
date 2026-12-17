---
title: "联网任务 HardFault/竞态/栈溢出场景下的TLS 证书校验与 SNI 审查"
description: "审查 TLS 客户端证书校验、SNI、时间同步与弱套件禁用；结合 联网任务 HardFault/竞态/栈溢出（ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r05", "AI 辅助代码审查", "新写", "rtos-net-crash", "topic/rtos"]
category: AI 辅助开发
round: R05
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF Fatal Errors 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Core Dump 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF FreeRTOS 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 看门狗文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "lwIP 2.1.x 官方文档 · https://www.nongnu.org/lwip/2_1_x/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 联网任务 HardFault/竞态/栈溢出场景下的TLS 证书校验与 SNI 审查

「联网任务 HardFault/竞态/栈溢出场景下的TLS 证书校验与 SNI 审查」不假设读者已记住手册细节，因此把对象「联网任务 HardFault/竞态/栈溢出」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D07-new-002）。 本页按 TLS 证书校验与 SNI 审查 组织：验收命令为 `openssl s_client -connect broker.example:8883 -servername brok…`，通过标准为「生产配置 verify required 且有 CA」，核验日期 2026-12-16；算例口径 种子 7257 示例：帧长 65 B、CRC16=0xAA89、RSSI -92 dBm、退避 4 s、输入约 577 token/输出约 177 token（示例单价折算 USD 0.000385）。

## 事实与参数锚点：联网任务 HardFault/竞态…（D07-new-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 联网任务 HardFault/竞态/栈溢出 · 记录 D07-new-002 |
| 主题焦点 | 审查 TLS 客户端证书校验、SNI、时间同步与弱套件禁用；结合 联网任务 HardFault/竞态/栈溢出（ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F… · 记录 D07-new-002 |
| 关键参数/锚点 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… · 记录 D07-new-002 |
| 寄存器/环境/约束 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… · 记录 D07-new-002 |
| 主验证命令 | `openssl s_client -connect broker.example:8883 -servername brok…` · 记录 D07-new-002 |
| 验收指标 | 生产配置 verify required 且有 CA · 记录 D07-new-002 |
| 适用版本/核验日期 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…；核验日期：2026-12-16 · 记录 D07-new-002 |

## 协议字段与现象速查：联网任务 HardFault/竞态…（D07-new-002）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840 (Cortex-M4F, Zephyr)… | 页面对象 RTOS 网络崩溃（D07-new-002） |
| 关键参数与范围 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SWD J-Link/ST-Link、UART 日志、RTT、晶振、复位脚、电源纹波、看门狗喂狗点 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py monitor ; espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf ; xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled. ; Core 0 register dump: PC : 0x42012345 PS : 0x00060033 ; Backtrace:… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7257 示例：帧长 65 B、CRC16=0xAA89、RSSI -92 dBm、退避 4 s、输入约 577 token/输出约 177 token（示例单价折算 USD 0.000385） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-fatal；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D07-new-002 的版本、链接与复查周期 |

## 具体事实（10 项）（D07-new-002）

- **事实 1：** 检查是否调用 esp_crt_bundle_attach 或显式 cert_pem，禁止 MBEDTLS_SSL_VERIFY_NONE 进入生产。（D07-new-002）
- **事实 2：** 主机名必须与证书 SAN/CN 匹配并发送 SNI；IP 直连需证书含 IP SAN。（D07-new-002）
- **事实 3：** TLS 1.3 与 1.2 均可，禁用 SSLv3/TLS1.0/1.1 与空加密套件；本地时间必须在证书有效期内。（D07-new-002）
- **事实 4：** 嵌入式在首次 HTTPS 前需 SNTP 同步时间，或使用证书 pinning；失败要返回明确错误码而非静默跳过。（D07-new-002）
- **事实 5：** Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D07-new-002）
- **事实 6：** Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D07-new-002）
- **事实 7：** CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D07-new-002）
- **事实 8：** FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark() 返回历史最小剩余栈（单位 StackType_t）。（D07-new-002）
- **事实 9：** 审查 TLS 客户端证书校验、SNI、时间同步与弱套件禁用：本页采用 联网任务 HardFault/竞态/栈溢出 作为落地对象，示例值均标注条件（D07-new-002）
- **事实 10：** 种子 7257 示例：帧长 65 B、CRC16=0xAA89、RSSI -92 dBm、退避 4 s、输入约 577 token/输出约 177 token（示例单价折算 USD 0.000385）（D07-new-002）

## 工程场景与边界条件：联网任务 HardFault/竞态…（D07-new-002）

把「联网任务 HardFault/竞态/栈溢出场景下的TLS 证书校验与 SNI 审查」当作一次可复跑的小工程（D07-new-002）：对象 联网任务 HardFault/竞态/栈溢出，关键约束 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…，并用 TLS 证书校验与 SNI 审查 固定变量。（记录 S7257-8448/1） 执行顺序采用单变量：先记录基线 `openssl s_client -connect broker.example:8883 -servername brok…`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S7257-8448/2）

现场核对项（D07-new-002）：FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark() 返回历史最小剩余栈（单位 StackType_t）（补充：见「联网任务 HardFault/竞态/栈溢出场景下的TLS 证书校验与 SNI 审查」）。（D07-new-002），同时保留 S7257-8448 的原始输出。 复核清单第 D07-new-002 项：种子 7257 示例：帧长 65 B、CRC16=0xAA89、RSSI -92 dBm、退避 4 s、输入约 577 token/输出约 177 token（示例单价折算 USD 0.000385）（D07-new-002）（编号 S7257-8448）。 在 D07-new-002 的核查（编号 S7257-8448）中，Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED；ESP32 异常打印 PC/EXCVADDR/Backtrace。

结合 TLS 证书校验与 SNI 审查，panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs；若与预期不符，按 S7257-8448 回到原始证据定位（D07-new-002）。 把上述事实落到 联网任务 HardFault/竞态/栈溢出 场景：典型故障现象：HardFault 随机出现（网络负载高时），最终以 `openssl s_client -connect broker.example:8883 -servername brok…` 输出复核（D07-new-002 / S7257-8448）。 示例值核对行（D07-new-002 / S7257-8448）：65 B、CRC16=0xAA89、-92 dBm、退避 4 s、token 577/177、费用 USD 0.000385。

若日志或抓包与预期不符，先复核 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE… 与版本信息，再调整假设（D07-new-002）（补充：见「联网任务 HardFault/竞态/栈溢出场景下的TLS 证书校验与 SNI 审查」）。（记录 S7257-8448/3） 完成后把本页 D07-new-002 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S7257-8448/4）

将 典型故障现象：栈溢出覆盖相邻任务 列为 D07-new-002 的必填证据（编号 S7257-8448）。 结合 TLS 证书校验与 SNI 审查，日志样例：Core 0 register dump: PC : 0x42012345 PS : 0x00060033；若与预期不符，按 S7257-8448 回到原始证据定位（D07-new-002）。 对 D07-new-002 而言，关闭证书校验导致中间人攻击，这是后续判定与回归的依据（S7257-8448）。 记录 D07-new-002/S7257-8448 的示例参数：65 B 帧、0xAA89 校验、-92 dBm、4 s 退避、577/177 token（USD 0.000385）。

阅读「联网任务 HardFault/竞态/栈溢出场景下的TLS 证书校验与 SNI 审查」（D07-new-002）前先确认 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…，再按 TLS 证书校验与 SNI 审查 收集证据并运行 `openssl s_client -connect broker.example:8883 -servername brok…`。（记录 S7257-8448/5） 示例值核对行（D07-new-002 / S7257-8448）：65 B、CRC16=0xAA89、-92 dBm、退避 4 s、token 577/177、费用 USD 0.000385。 最终交付包含：证据包、命令记录、种子 7257 示例：帧长 65 B、CRC16=0xAA89、RSSI -92 dBm、退避 4 s、输入约 577 token/输出约 177 token（示例单价折算 USD 0.000385） 的预算说明、风险清单与验收签字。（记录 S7257-8448/6）

检查 D07-new-002 时不要漏掉：设备 RTC 未同步导致证书 NotBefore 校验失败；把它对应到编号 S7257-8448 的命令输出。 另一条可核验信息：生产配置 verify required 且有 CA；它决定 联网任务 HardFault/竞态/栈溢出 的排错顺序与回退点（D07-new-002 / S7257-8448）。 现场核对项（D07-new-002）：检查 sdkconfig/mbedtls 配置与证书加载代码，同时保留 S7257-8448 的原始输出。

## 关键结论与口径（8 条）（D07-new-002）

1. **范围与完成定义。** 「联网任务 HardFault/竞态/栈溢出场景下的TLS 证书校验与 SNI 审查」的第一约束是边界：对象 联网任务 HardFault/竞态/栈溢出，方法 TLS 证书校验与 SNI 审查，禁止把示例值当实测，任何范围外优化另立任务。 记录 D07-new-002：对象 联网任务 HardFault/竞态/栈溢出，方法 TLS 证书校验与 SNI 审查，验收命令 `openssl s_client -connect broker.example:8883 -servername brok…`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。 本页输入标识 review-tls-config，来源锚点 ESP-IDF Fatal Errors 文档，算例/预算 种子 7257 示例：帧长 65 B、CRC16=0xAA89、RSSI -92 dBm、退避 4 s、输入约 577 token/输出约 177 token（示例单价折算 USD 0.000385）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例 种子 7257 示例：帧长 65 B、CRC16=0xAA89、RSSI -92 dBm、退避 4 s、输入约 577 token/输出约 177 token（示例单价折算 USD 0.000385） 仅用于说明计算口径。 核验口径 D07-new-002：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…；寄存器/字段 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。 步骤记录 D07-new-002：先执行 `openssl s_client -connect broker.example:8883 -servername brok…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。 通过标准（D07-new-002）：生产配置 verify required 且有 CA；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。 反例记录（D07-new-002）：关闭证书校验导致中间人攻击；次级风险 缺少 SNI 被多域名服务器拒绝。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。 边界记录（D07-new-002）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。 复查安排（D07-new-002）：下次重跑 `openssl s_client -connect broker.example:8883 -servername brok…`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D07-new-002）

以下命令按 联网任务 HardFault/竞态/栈溢出 与 TLS 证书校验与 SNI 审查 的路径改写后执行，输出与版本需保存到证据目录（记录 D07-new-002）（补充：见「联网任务 HardFault/竞态/栈溢出场景下的TLS 证书校验与 SNI 审查」）。

```bash
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
openssl x509 -in server.crt -noout -dates -subject -ext subjectAltName
idf.py menuconfig  # Component config -> mbedTLS
idf.py monitor
espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf
# 证据保存与校验：种子 7257 示例：帧长 65 B、CRC16=0xAA89、RSSI -92 dBm、退避 4 s、输入约 577 token/输出约 177 token（示例单价折算 USD 0.000385）
sha256sum evidence_D07-new-002.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D07-new-002）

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

## 判定矩阵与证据（D07-new-002）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「联网任务 HardFault/竞态…」核对：HardFault 随机出现 | 空指针/野指针/栈溢出/中断优先级违规 | CFSR/HFSR + addr2line + coredump | PC/LR 定位到具体函数且修复后复现 0 次 |
| 检查维度 2 | 「联网任务 HardFault/竞态…」核对：任务卡死但 WDT 未触发 | 未订阅看门狗或喂狗点错误 | esp_task_wdt 状态 + 任务列表 | 阻塞任务超时触发 TWDT 并打印任务名 |
| 检查维度 3 | 「联网任务 HardFault/竞态…」核对：栈溢出 | 任务栈过小或大数组在栈上 | uxTaskGetStackHighWaterMark + 栈溢出 hook | 所有任务水线 ≥25% 栈大小 |
| 检查维度 4 | 「联网任务 HardFault/竞态…」核对：生产配置 verify required 且有 CA | 是否满足「生产配置 verify required 且有 CA」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D07-new-002） |
| 检查维度 5 | 「联网任务 HardFault/竞态…」核对：SNI 与 SAN 匹配 | 是否满足「SNI 与 SAN 匹配」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D07-new-002） |

## 时间窗口与预算（D07-new-002）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 577 token / 输出约 177 token | 按示例单价折算 USD 0.000385；种子 7257 示例：帧长 65 B、CRC16=0xAA89、RSSI -92 dBm、退避 4 s、输入约 577 token/输出约 177 token（示例单价折算 USD 0.000385） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -92 dBm，帧长 65 B，CRC16=0xAA89 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D07-new-002 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D07-new-002）

- **误区 1：** 把「关闭证书校验导致中间人攻击」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D07-new-002）。 纠正：缺少 SNI 被多域名服务器拒绝（记录 D07-new-002）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Fatal Errors 文档 的适用版本/章节需与 联网任务 HardFault/竞态/栈溢出 匹配（D07-new-002）。 纠正：设备 RTC 未同步导致证书 NotBefore 校验失败（记录 D07-new-002）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 缺少 SNI 被多域名服务器拒绝，必须保留失败输出与 diff（D07-new-002）。 纠正：私钥/口令硬编码进源码与日志（记录 D07-new-002）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7257 示例：帧长 65 B、CRC16=0xAA89、RSSI -92 dBm、退避 4 s、输入约 577 token/输出约 177 token（示例单价折算 USD 0.000385） 仅作口径说明，上板需仪器与环境记录（D07-new-002）。 纠正：网络回调中阻塞/递归导致栈溢出（记录 D07-new-002）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D07-new-002）。 纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D07-new-002）。

## 签字前检查（D07-new-002）

- [ ] 生产配置 verify required 且有 CA（D07-new-002）
- [ ] SNI 与 SAN 匹配（D07-new-002）
- [ ] 时间未同步时明确报错（D07-new-002）
- [ ] 证书过期测试用例通过（D07-new-002）
- [ ] 24 h 压力测试 0 HardFault（D07-new-002）
- [ ] 所有任务水线 ≥25%（D07-new-002）
- [ ] 已保存 `openssl s_client -connect broker.example:8883 -servername brok…` 的原始输出、退出码与版本/日期（2026-12-16…（D07-new-002）
- [ ] 已核对 ESP-IDF Fatal Errors 文档 的适用版本/章节并标注来源（D07-new-002）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D07-new-002）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D07-new-002）

## 参考与互链（D07-new-002）

- R05 配套深化页：[r05-deepen-002-review-tls-config-failure-postmortem.md](r05-deepen-002-review-tls-config-failure-postmortem.md)
- R05 原位补强原页：[r01-006-license-review-supply-chain.md](r01-006-license-review-supply-chain.md)
- 同模块关联：[r05-003-review-ble-lifecycle.md](r05-003-review-ble-lifecycle.md)
- 跨模块阅读 D10：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)

## 来源与核验日期（D07-new-002）

以下来源用于「联网任务 HardFault/竞态/栈溢出场景下的TLS…」R05 口径核对（记录 D07-new-002），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Fatal Errors 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-002）
- ESP-IDF Core Dump 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-002）
- ESP-IDF FreeRTOS 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-002）
- ESP-IDF 看门狗文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-002）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-002）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-002）
