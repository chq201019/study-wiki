---
title: "联网任务 HardFault/竞态/栈溢出场景下的联网设备攻击面复核"
description: "复核固件联网后的端口、服务、默认凭据、调试接口与升级通道；结合联网任务 HardFault/竞态/栈溢出（ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d13", "安全、隐私与合规许可", "rtos-net-crash", "topic/rtos"]
category: AI 辅助开发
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

# 联网任务 HardFault/竞态/栈溢出场景下的联网设备攻击面复核

「联网任务 HardFault/竞态/栈溢出场景下的联网设备攻击面复核」不假设读者已记住手册细节，因此把对象「联网任务 HardFault/竞态/栈溢出」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D13-new-012）。本页按联网设备攻击面复核组织：验收命令为 `nmap -sT -Pn -p- 192.0.2.50`，通过标准为「端口清单与关闭理由」，核验日期 2026-12-16；算例口径种子 4308 示例：帧长 116 B、CRC16=0xD694、RSSI -58 dBm、退避 8 s、输入约 428 token/输出约 588 token（示例单价折算 USD 0.000834）。

## 场景事实卡：联网任务 HardFault/竞态…（D13-new-012）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 联网任务 HardFault/竞态/栈溢出 · 记录 D13-new-012 |
| 主题焦点 | 复核固件联网后的端口、服务、默认凭据、调试接口与升级通道；结合联网任务 HardFault/竞态/栈溢出（ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F,… · 记录 D13-new-012 |
| 关键参数/锚点 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… · 记录 D13-new-012 |
| 寄存器/环境/约束 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… · 记录 D13-new-012 |
| 主验证命令 | `nmap -sT -Pn -p- 192.0.2.50` · 记录 D13-new-012 |
| 验收指标 | 端口清单与关闭理由 · 记录 D13-new-012 |
| 适用版本/核验日期 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…；核验日期：2026-12-16 · 记录 D13-new-012 |

## 硬件/网络参数速查：联网任务 HardFault/竞态…（D13-new-012）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840 (Cortex-M4F, Zephyr)… | 页面对象 RTOS 网络崩溃（D13-new-012） |
| 关键参数与范围 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SWD J-Link/ST-Link、UART 日志、RTT、晶振、复位脚、电源纹波、看门狗喂狗点 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py monitor ; espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf ; xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled. ; Core 0 register dump: PC : 0x42012345 PS : 0x00060033 ; Backtrace:… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4308 示例：帧长 116 B、CRC16=0xD694、RSSI -58 dBm、退避 8 s、输入约 428 token/输出约 588 token（示例单价折算 USD 0.000834） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-fatal；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D13-new-012 的版本、链接与复查周期 |

## 事实与参数记录（D13-new-012）

- **事实 1：** 列出所有开放端口/服务（调试 80/443/22/23、配网 AP、OTA），关闭不必要服务。（D13-new-012）
- **事实 2：** 默认口令强制首次修改，调试口/串口鉴权，禁用 Telnet/明文管理。（D13-new-012）
- **事实 3：** TLS 证书校验双向/单向明确，OTA 验签与回滚不可绕过。（D13-new-012）
- **事实 4：** 日志/诊断接口不泄露堆栈、内存与凭据；fuzz 网络解析器检查崩溃。（D13-new-012）
- **事实 5：** Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D13-new-012）
- **事实 6：** Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D13-new-012）
- **事实 7：** CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D13-new-012）
- **事实 8：** FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark 返回历史最小剩余栈（单位 StackType_t）。（D13-new-012）
- **事实 9：** 复核固件联网后的端口、服务、默认凭据、调试接口与升级通道：本页采用联网任务 HardFault/竞态/栈溢出作为落地对象，示例值均标注条件（D13-new-012）
- **事实 10：** 种子 4308 示例：帧长 116 B、CRC16=0xD694、RSSI -58 dBm、退避 8 s、输入约 428 token/输出约 588 token（示例单价折算 USD 0.000834）（D13-new-012）

## 场景拆解与适用边界：联网任务 HardFault/竞态…（D13-new-012）

「联网任务 HardFault/竞态/栈溢出场景下的联网设备攻击面复核」（D13-new-012）不假设读者记住手册细节，先把联网任务 HardFault/竞态/栈溢出的寄存器/协议字段与联网设备攻击面复核的观测点放到同一证据目录。（记录 S4308-2982/1） 如果 ESP-IDF Fatal Errors 文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S4308-2982/2）

对 D13-new-012 而言，panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs，这是后续判定与回归的依据（S4308-2982）。对 D13-new-012 的验收而言，典型故障现象：HardFault 随机出现（网络负载高时）；核对通过后登记 S4308-2982。将典型故障现象：栈溢出覆盖相邻任务列为 D13-new-012 的必填证据（编号 S4308-2982）。

在执行记录中补充：日志样例：Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled.，并由 D13-new-012 的验收清单核对（S4308-2982）。从联网任务 HardFault/竞态/栈溢出的观测点出发，日志样例：Backtrace: 0x42012345:0x3fc91234 0x4200abcd:0x3fc91260；D13-new-012 的复跑结果记入 S4308-2982。示例值核对行（D13-new-012 / S4308-2982）：116 B、CRC16=0xD694、-58 dBm、退避 8 s、token 428/588、费用 USD 0.000834。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 ESP-IDF Fatal Errors 文档的版本与访问日期（补充：见「联网任务 HardFault/竞态/栈溢出场景下的联网设备攻击面复核」）。（记录 S4308-2982/3） 记录 D13-new-012 的下一步：按 `nmap -sT -Pn -p- 192.0.2.50` 复跑并保存输出；若仍失败，把 SoftAP 长期开启无超时写成最小反例。（记录 S4308-2982/4）

现场核对项（D13-new-012）：调试 telnet/串口无鉴权，同时保留 S4308-2982 的原始输出。面向联网任务 HardFault/竞态/栈溢出，做网络 fuzz 与畸形包测试；若偏差超阈值，按 D13-new-012 的步骤回退（S4308-2982）。工作底稿里应保留这一条：默认口令强制首次修改，调试口/串口鉴权，禁用 Telnet/明文管理。（D13-new-012）（D13-new-012 / S4308-2982）。编号 S4308-2982（D13-new-012）的算例条件：CRC16=0xD694，帧长 116 B，信号 -58 dBm，重试退避 8 s，预算 428+588 token（USD 0.000834）。

页面 D13-new-012 以联网任务 HardFault/竞态/栈溢出为中心，不做范围外改动；主线联网设备攻击面复核，种子 4308 示例：帧长 116 B、CRC16=0xD694、RSSI -58 dBm、退避 8 s、输入约 428 token/输出约 588 token（示例单价折算 USD 0.000834）。（记录 S4308-2982/5） 记录 D13-new-012/S4308-2982 的示例参数：116 B 帧、0xD694 校验、-58 dBm、8 s 退避、428/588 token（USD 0.000834）。完成后把本页 D13-new-012 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S4308-2982/6）

将日志/诊断接口不泄露堆栈、内存与凭据；fuzz 网络解析器检查崩溃。（D13-new-012） 列为 D13-new-012 的必填证据（编号 S4308-2982）。结合联网设备攻击面复核，Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D13-new-012）；若与预期不符，按 S4308-2982 回到原始证据定位（D13-new-012）。现场核对项（D13-new-012）：FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark 返回历史最小剩余栈（单位 StackType_t）（补充：见「联网任务 HardFault/竞态/栈溢出场景下的联网设备攻击面复核」）。（D13-new-012），同时保留 S4308-2982 的原始输出。

## 方法要点（8 条）（D13-new-012）

1. **范围与完成定义。** 处理「联网任务 HardFault/竞态/栈溢出场景下的联网设备攻击面复核」时先固定完成定义：以 `nmap -sT -Pn -p- 192.0.2.50` 复跑并满足「端口清单与关闭理由」，改动范围限定在联网任务 HardFault/竞态/栈溢出，不顺手修改无关模块。记录 D13-new-012：对象联网任务 HardFault/竞态/栈溢出，方法联网设备攻击面复核，验收命令 `nmap -sT -Pn -p- 192.0.2.50`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF Fatal Errors 文档，噪声日志先裁剪并保留行号。本页输入标识 attack-surface-review，来源锚点 ESP-IDF Fatal Errors 文档，算例/预算种子 4308 示例：帧长 116 B、CRC16=0xD694、RSSI -58 dBm、退避 8 s、输入约 428 token/输出约 588 token（示例单价折算 USD 0.000834）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF Fatal Errors 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D13-new-012：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…；寄存器/字段 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D13-new-012：先执行 `nmap -sT -Pn -p- 192.0.2.50` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D13-new-012）：端口清单与关闭理由；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D13-new-012）：SoftAP 长期开启无超时；次级风险调试 telnet/串口无鉴权。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D13-new-012）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D13-new-012）：下次重跑 `nmap -sT -Pn -p- 192.0.2.50`，更新来源日期与遗留项清单。

## 可执行示例与模板（D13-new-012）

以下命令按联网任务 HardFault/竞态/栈溢出与联网设备攻击面复核的路径改写后执行，输出与版本需保存到证据目录（记录 D13-new-012）。

```bash
nmap -sT -Pn -p- 192.0.2.50
ss -tulpn
curl -s http://device/ | head -20
idf.py monitor
espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf
# 证据保存与校验：种子 4308 示例：帧长 116 B、CRC16=0xD694、RSSI -58 dBm、退避 8 s、输入约 428 token/输出约 588 token（示例单价折算 USD 0.000834）
sha256sum evidence_D13-new-012.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D13-new-012）

```json
{
  "topic": "attack-surface-review",
  "domain": "rtos-net-crash",
  "steps": [
    "端口扫描与固件配置检查。",
    "核对默认凭据/调试接口。"
  ],
  "checks": [
    "端口清单与关闭理由",
    "默认凭据已消除",
    "fuzz 无崩溃"
  ],
  "source": "ESP-IDF Fatal Errors 文档",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D13-new-012）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「联网任务 HardFault/竞态…」核对：HardFault 随机出现 | 空指针/野指针/栈溢出/中断优先级违规 | CFSR/HFSR + addr2line + coredump | PC/LR 定位到具体函数且修复后复现 0 次 |
| 检查维度 2 | 「联网任务 HardFault/竞态…」核对：任务卡死但 WDT 未触发 | 未订阅看门狗或喂狗点错误 | esp_task_wdt 状态 + 任务列表 | 阻塞任务超时触发 TWDT 并打印任务名 |
| 检查维度 3 | 「联网任务 HardFault/竞态…」核对：栈溢出 | 任务栈过小或大数组在栈上 | uxTaskGetStackHighWaterMark + 栈溢出 hook | 所有任务水线 ≥25% 栈大小 |
| 检查维度 4 | 「联网任务 HardFault/竞态…」核对：端口清单与关闭理由 | 是否满足「端口清单与关闭理由」 | 命令 `nmap -sT -Pn -p- 192.0.2.50` 输出/日志 | 通过 / 需复核（D13-new-012） |
| 检查维度 5 | 「联网任务 HardFault/竞态…」核对：默认凭据已消除 | 是否满足「默认凭据已消除」 | 命令 `nmap -sT -Pn -p- 192.0.2.50` 输出/日志 | 通过 / 需复核（D13-new-012） |

## 时间窗口与预算（D13-new-012）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 428 token / 输出约 588 token | 按示例单价折算 USD 0.000834；种子 4308 示例：帧长 116 B、CRC16=0xD694、RSSI -58 dBm、退避 8 s、输入约 428 token/输出约 588 token（示例单价折算 USD 0.000834） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -58 dBm，帧长 116 B，CRC16=0xD694 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D13-new-012 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D13-new-012）

- **误区 1：** 把「SoftAP 长期开启无超时」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D13-new-012）。纠正：调试 telnet/串口无鉴权（记录 D13-new-012）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Fatal Errors 文档的适用版本/章节需与联网任务 HardFault/竞态/栈溢出匹配（D13-new-012）。纠正：HTTP 管理页明文（记录 D13-new-012）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖调试 telnet/串口无鉴权，必须保留失败输出与 diff（D13-new-012）。纠正：OTA 不验签（记录 D13-new-012）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4308 示例：帧长 116 B、CRC16=0xD694、RSSI -58 dBm、退避 8 s、输入约 428 token/输出约 588 token（示例单价折算 USD 0.000834） 仅作口径说明，上板需仪器与环境记录（D13-new-012）。纠正：网络回调中阻塞/递归导致栈溢出（记录 D13-new-012）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D13-new-012）。纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D13-new-012）。

## 验收检查清单（D13-new-012）

- [ ] 端口清单与关闭理由（D13-new-012）
- [ ] 默认凭据已消除（D13-new-012）
- [ ] fuzz 无崩溃（D13-new-012）
- [ ] TLS/OTA 校验有效（D13-new-012）
- [ ] 24 h 压力测试 0 HardFault（D13-new-012）
- [ ] 所有任务水线 ≥25%（D13-new-012）
- [ ] 已保存 `nmap -sT -Pn -p- 192.0.2.50` 的原始输出、退出码与版本/日期（2026-12-16）（D13-new-012）
- [ ] 已核对 ESP-IDF Fatal Errors 文档的适用版本/章节并标注来源（D13-new-012）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D13-new-012）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D13-new-012）

## 延伸阅读（D13-new-012）

- 同模块关联：[r05-010-ota-signing-key.md](r05-010-ota-signing-key.md)
- 跨模块阅读 D16：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D15）：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)
- 跨模块入口（D18）：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)

## 来源与访问日期（D13-new-012）

以下来源用于「联网任务 HardFault/竞态/栈溢出场景下的联网设备攻击面…」 口径核对（记录 D13-new-012），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Fatal Errors 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-012）
- ESP-IDF Core Dump 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-012）
- ESP-IDF FreeRTOS 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-012）
- ESP-IDF 看门狗文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-012）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-012）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-012）

---

**上一篇**：[抓包合规与告知：以太网 PHY 实战](./r05-011-capture-compliance.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[密钥泄露应急分诊：BLE GATT 实战——抓包/串口命令审批与沙箱](./r05-deepen-001-secret-leak-triage-capture-perm.md)
