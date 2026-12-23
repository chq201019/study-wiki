---
title: "深化：Socket/句柄/内存泄漏审查：RTOS 网络崩溃实战——网络出口、代理与离线回退"
description: "网络出口、代理与离线回退：围绕「Socket/句柄/内存泄漏审查：RTOS 网络崩溃实战」补充联网任务 HardFault/竞态/栈溢出场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d07", "AI 辅助代码审查", "rtos-net-crash", "topic/rtos"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d07-ai-code-review/r05-006-review-socket-leak.md"
sources:
  - "ESP-IDF Fatal Errors 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Core Dump 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF FreeRTOS 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 看门狗文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "lwIP 2.1.x 官方文档 · https://www.nongnu.org/lwip/2_1_x/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Socket/句柄/内存泄漏审查：RTOS 网络崩溃实战——网络出口、代理与离线回退

「深化：Socket/句柄/内存泄漏审查：RTOS 网络崩溃实战——网络出口、代理与离线回退」不假设读者已记住手册细节，因此把对象「联网任务 HardFault/竞态/栈溢出」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D07-deepen-006）。本页按网络出口、代理与离线回退组织：验收命令为 `idf.py size-components`，通过标准为「1000 次失败重连后 fd/堆稳定」，核验日期 2026-12-16；算例口径种子 7658 示例：帧长 106 B、CRC16=0x48CA、RSSI -53 dBm、退避 8 s、输入约 978 token/输出约 578 token（示例单价折算 USD 0.000987）。

## 场景锚点与输入事实：深化：Socket/句柄/内存泄漏审查…（D07-deepen-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 联网任务 HardFault/竞态/栈溢出 · 记录 D07-deepen-006 |
| 主题焦点 | 网络出口、代理与离线回退：围绕「Socket/句柄/内存泄漏审查：RTOS 网络崩溃实战」补充联网任务 HardFault/竞态/栈溢出场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D07-deepen-006 |
| 关键参数/锚点 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… · 记录 D07-deepen-006 |
| 寄存器/环境/约束 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… · 记录 D07-deepen-006 |
| 主验证命令 | `idf.py size-components` · 记录 D07-deepen-006 |
| 验收指标 | 1000 次失败重连后 fd/堆稳定 · 记录 D07-deepen-006 |
| 适用版本/核验日期 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…；核验日期：2026-12-16 · 记录 D07-deepen-006 |

## 参数、时序与日志速查：深化：Socket/句柄/内存泄漏审查…（D07-deepen-006）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840 (Cortex-M4F, Zephyr)… | 页面对象 RTOS 网络崩溃（D07-deepen-006） |
| 关键参数与范围 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SWD J-Link/ST-Link、UART 日志、RTT、晶振、复位脚、电源纹波、看门狗喂狗点 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py monitor ; espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf ; xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled. ; Core 0 register dump: PC : 0x42012345 PS : 0x00060033 ; Backtrace:… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7658 示例：帧长 106 B、CRC16=0x48CA、RSSI -53 dBm、退避 8 s、输入约 978 token/输出约 578 token（示例单价折算 USD 0.000987） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-fatal；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D07-deepen-006 的版本、链接与复查周期 |

## 可核验事实清单（D07-deepen-006）

- **事实 1：** 每条错误返回路径都要关闭 socket/fd；connect/recv/send 失败后调用 close 并置 -1。（D07-deepen-006）
- **事实 2：** LwIP pbuf/socket 数量受配置限制（MEMP_NUM_TCP_PCB/MAX_SOCKETS），泄漏会表现为 errno=ENFILE/ERR_MEM。（D07-deepen-006）
- **事实 3：** TLS 会话、MQTT 客户端与 HTTP 句柄需在失败路径 destroy，不能只依赖重连覆盖。（D07-deepen-006）
- **事实 4：** 堆内存分配检查 NULL 返回并在失败时释放已分配资源；记录 heap 水位与最小空闲堆。（D07-deepen-006）
- **事实 5：** Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D07-deepen-006）
- **事实 6：** Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D07-deepen-006）
- **事实 7：** CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D07-deepen-006）
- **事实 8：** FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark 返回历史最小剩余栈（单位 StackType_t）。（D07-deepen-006）
- **事实 9：** 审查 LwIP socket、pbuf、定时器与堆分配的生命周期：本页采用联网任务 HardFault/竞态/栈溢出作为落地对象，示例值均标注条件（D07-deepen-006）
- **事实 10：** 种子 7658 示例：帧长 106 B、CRC16=0x48CA、RSSI -53 dBm、退避 8 s、输入约 978 token/输出约 578 token（示例单价折算 USD 0.000987）（D07-deepen-006）

## 场景拆解与工程边界：深化：Socket/句柄/内存泄漏审查…（D07-deepen-006）

「深化：Socket/句柄/内存泄漏审查：RTOS 网络崩溃实战——网络出口、代理与离线回退」是 D07-deepen-006 的核心记录：对象联网任务 HardFault/竞态/栈溢出，方法网络出口、代理与离线回退，所有数值均标注来源/测试条件，种子 7658 示例：帧长 106 B、CRC16=0x48CA、RSSI -53 dBm、退避 8 s、输入约 978 token/输出约 578 token（示例单价折算 USD 0.000987）（补充：见「深化：Socket/句柄/内存泄漏审查：RTOS 网络崩溃实战——网络出口、代理与离线回退」）。（记录 S7658-7471/1） 每条结论都对应 ESP-IDF Fatal Errors 文档的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D07-deepen-006）。（记录 S7658-7471/2）

在 D07-deepen-006 的证据表中补一行：审查 LwIP socket、pbuf、定时器与堆分配的生命周期：本页采用联网任务 HardFault/竞态/栈溢出作为落地对象，示例值均标注条件（D07-deepen-006）（编号 S7658-7471）。现场记录要点：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程；填写时附上 D07-deepen-006 与编号 S7658-7471。对 D07-deepen-006 而言，panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs，这是后续判定与回归的依据（S7658-7471）。

执行网络出口、代理与离线回退时注意：J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计；最终由 D07-deepen-006 的清单核验（S7658-7471）。把上述事实落到联网任务 HardFault/竞态/栈溢出场景：典型故障现象：任务卡死但看门狗未触发，最终以 `idf.py size-components` 输出复核（D07-deepen-006 / S7658-7471）（补充：见「深化：Socket/句柄/内存泄漏审查：RTOS 网络崩溃实战——网络出口、代理与离线回退」）。本页 D07-deepen-006 的种子算例（S7658-7471）：帧长 106 B、CRC16=0x48CA、RSSI -53 dBm、退避 8 s、输入约 978 token/输出约 578 token（USD 0.000987）（补充：见「深化：Socket/句柄/内存泄漏审查：RTOS 网络崩溃实战——网络出口、代理与离线回退」）。

关键参数包括任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…，寄存器/协议字段涉及 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…；任何示例值都写成可复算条件而非“实测”口吻（补充：见「深化：Socket/句柄/内存泄漏审查：RTOS 网络崩溃实战——网络出口、代理与离线回退」）。（记录 S7658-7471/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D07-deepen-006 记录不得只留结论。（记录 S7658-7471/4）

在 D07-deepen-006 的证据表中补一行：日志样例：Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled.（编号 S7658-7471）。执行网络出口、代理与离线回退时注意：日志样例：Backtrace: 0x42012345:0x3fc91234 0x4200abcd:0x3fc91260；最终由 D07-deepen-006 的清单核验（S7658-7471）。对 D07-deepen-006 而言，重连创建新客户端不销毁旧的，这是后续判定与回归的依据（S7658-7471）。本页 D07-deepen-006 的种子算例（S7658-7471）：帧长 106 B、CRC16=0x48CA、RSSI -53 dBm、退避 8 s、输入约 978 token/输出约 578 token（USD 0.000987）（补充：见「深化：Socket/句柄/内存泄漏审查：RTOS 网络崩溃实战——网络出口、代理与离线回退」）。

「深化：Socket/句柄/内存泄漏审查：RTOS 网络崩溃实战——网络出口、代理与离线回退」是 D07-deepen-006 的核心记录：对象联网任务 HardFault/竞态/栈溢出，方法网络出口、代理与离线回退，所有数值均标注来源/测试条件，种子 7658 示例：帧长 106 B、CRC16=0x48CA、RSSI -53 dBm、退避 8 s、输入约 978 token/输出约 578 token（示例单价折算 USD 0.000987）（补充：见「深化：Socket/句柄/内存泄漏审查：RTOS 网络崩溃实战——网络出口、代理与离线回退」）。（记录 S7658-7471/5） 对 D07-deepen-006 的预算口径（S7658-7471）：输入 978 token、输出 578 token、折算 USD 0.000987；伴随 0x48CA/106 B/-53 dBm/8 s 的复算参数。完成后把本页 D07-deepen-006 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S7658-7471/6）

检查 D07-deepen-006 时不要漏掉：定时器/事件回调持有已释放对象；把它对应到编号 S7658-7471 的命令输出。从风险控制角度，heap 最小空闲 > 安全阈值；在 D07-deepen-006 中把它写成失败注入或回归用例（S7658-7471）。记录 D07-deepen-006 的关键前提：静态审视所有 socket/句柄创建与释放路径；对应 S7658-7471 的证据文件。

## 实践要点速览（8 条）（D07-deepen-006）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `idf.py size-components` 的退出码/摘要，再决定是否修改配置或代码。记录 D07-deepen-006：对象联网任务 HardFault/竞态/栈溢出，方法网络出口、代理与离线回退，验收命令 `idf.py size-components`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF Fatal Errors 文档，噪声日志先裁剪并保留行号。本页输入标识 review-socket-leak-egress-offline，来源锚点 ESP-IDF Fatal Errors 文档，算例/预算种子 7658 示例：帧长 106 B、CRC16=0x48CA、RSSI -53 dBm、退避 8 s、输入约 978 token/输出约 578 token（示例单价折算 USD 0.000987）。
3. **事实参数与口径。** 参数与寄存器以 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE… 为准，写清单位、位宽与条件（如任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…）；涉及写 1 清除/只读位需回读确认。核验口径 D07-deepen-006：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…；寄存器/字段 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D07-deepen-006：先执行 `idf.py size-components` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D07-deepen-006）：1000 次失败重连后 fd/堆稳定；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D07-deepen-006）：错误路径遗漏 close；次级风险重连创建新客户端不销毁旧的。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 7658 示例：帧长 106 B、CRC16=0x48CA、RSSI -53 dBm、退避 8 s、输入约 978 token/输出约 578 token（示例单价折算 USD 0.000987） 记录。边界记录（D07-deepen-006）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D07-deepen-006）：下次重跑 `idf.py size-components`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D07-deepen-006）

以下命令按联网任务 HardFault/竞态/栈溢出与网络出口、代理与离线回退的路径改写后执行，输出与版本需保存到证据目录（记录 D07-deepen-006）（补充：见「深化：Socket/句柄/内存泄漏审查：RTOS 网络崩溃实战——网络出口、代理与离线回退」）。

```bash
idf.py size-components
heap_caps_print_heap_info(MALLOC_CAP_INTERNAL)
ss -tanp | wc -l
netstat -ant | awk '$6=="ESTABLISHED"' | wc -l
idf.py monitor
espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf
# 证据保存与校验：种子 7658 示例：帧长 106 B、CRC16=0x48CA、RSSI -53 dBm、退避 8 s、输入约 978 token/输出约 578 token（示例单价折算 USD 0.000987）
sha256sum evidence_D07-deepen-006.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D07-deepen-006）

```json
{
  "topic": "review-socket-leak",
  "domain": "rtos-net-crash",
  "steps": [
    "静态审视所有 socket/句柄创建与释放路径。",
    "运行 1000 次连接/断开/超时注入并记录 fd 数、堆空闲。"
  ],
  "checks": [
    "1000 次失败重连后 fd/堆稳定",
    "所有错误分支释放资源",
    "heap 最小空闲 > 安全阈值"
  ],
  "source": "ESP-IDF Fatal Errors 文档",
  "verified_at": "2026-12-16"
}
```

## 证据与判定表（D07-deepen-006）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：Socket/句柄/内存泄漏审查：RTOS…」核对：HardFault 随机出现 | 空指针/野指针/栈溢出/中断优先级违规 | CFSR/HFSR + addr2line + coredump | PC/LR 定位到具体函数且修复后复现 0 次 |
| 检查维度 2 | 「深化：Socket/句柄/内存泄漏审查：RTOS…」核对：任务卡死但 WDT 未触发 | 未订阅看门狗或喂狗点错误 | esp_task_wdt 状态 + 任务列表 | 阻塞任务超时触发 TWDT 并打印任务名 |
| 检查维度 3 | 「深化：Socket/句柄/内存泄漏审查：RTOS…」核对：栈溢出 | 任务栈过小或大数组在栈上 | uxTaskGetStackHighWaterMark + 栈溢出 hook | 所有任务水线 ≥25% 栈大小 |
| 检查维度 4 | 「深化：Socket/句柄/内存泄漏审查：RTOS…」核对：1000 次失败重连后 fd/堆稳定 | 是否满足「1000 次失败重连后 fd/堆稳定」 | 命令 `idf.py size-components` 输出/日志 | 通过 / 需复核（D07-deepen-006） |
| 检查维度 5 | 「深化：Socket/句柄/内存泄漏审查：RTOS…」核对：所有错误分支释放资源 | 是否满足「所有错误分支释放资源」 | 命令 `idf.py size-components` 输出/日志 | 通过 / 需复核（D07-deepen-006） |

## 时间窗口与预算（D07-deepen-006）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 978 token / 输出约 578 token | 按示例单价折算 USD 0.000987；种子 7658 示例：帧长 106 B、CRC16=0x48CA、RSSI -53 dBm、退避 8 s、输入约 978 token/输出约 578 token（示例单价折算 USD 0.000987） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -53 dBm，帧长 106 B，CRC16=0x48CA | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D07-deepen-006 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D07-deepen-006）

- **误区 1：** 把「错误路径遗漏 close」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D07-deepen-006）。纠正：重连创建新客户端不销毁旧的（记录 D07-deepen-006）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Fatal Errors 文档的适用版本/章节需与联网任务 HardFault/竞态/栈溢出匹配（D07-deepen-006）。纠正：TLS 握手失败后未释放上下文（记录 D07-deepen-006）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖重连创建新客户端不销毁旧的，必须保留失败输出与 diff（D07-deepen-006）。纠正：定时器/事件回调持有已释放对象（记录 D07-deepen-006）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7658 示例：帧长 106 B、CRC16=0x48CA、RSSI -53 dBm、退避 8 s、输入约 978 token/输出约 578 token（示例单价折算 USD 0.000987） 仅作口径说明，上板需仪器与环境记录（D07-deepen-006）。纠正：网络回调中阻塞/递归导致栈溢出（记录 D07-deepen-006）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D07-deepen-006）。纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D07-deepen-006）。

## 验收检查清单（D07-deepen-006）

- [ ] 1000 次失败重连后 fd/堆稳定（D07-deepen-006）
- [ ] 所有错误分支释放资源（D07-deepen-006）
- [ ] heap 最小空闲 > 安全阈值（D07-deepen-006）
- [ ] 压力测试 1 h 无 ERR_MEM（D07-deepen-006）
- [ ] 24 h 压力测试 0 HardFault（D07-deepen-006）
- [ ] 所有任务水线 ≥25%（D07-deepen-006）
- [ ] 已保存 `idf.py size-components` 的原始输出、退出码与版本/日期（2026-12-16）（D07-deepen-006）
- [ ] 已核对 ESP-IDF Fatal Errors 文档的适用版本/章节并标注来源（D07-deepen-006）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D07-deepen-006）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D07-deepen-006）

## 参考与互链（D07-deepen-006）

- 基础页：[r05-006-review-socket-leak.md](r05-006-review-socket-leak.md)
- 同模块关联：[r05-deepen-005-review-tcp-framing-handoff.md](r05-deepen-005-review-tcp-framing-handoff.md)
- 跨模块阅读 D10：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)

## 来源与口径核对（D07-deepen-006）

以下来源用于「深化：Socket/句柄/内存泄漏审查：RTOS 网络崩溃…」 口径核对（记录 D07-deepen-006），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Fatal Errors 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-006）
- ESP-IDF Core Dump 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-006）
- ESP-IDF FreeRTOS 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-006）
- ESP-IDF 看门狗文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-006）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-006）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-006）

---

**上一篇**：[以太网 PHY项目TCP 粘包/半包与长度字段审查指南——团队交接与知识沉淀](./r05-deepen-005-review-tcp-framing-handoff.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BLE GATT/GAP 连接与通知场景下的日志与抓包中的凭据泄漏审查——抓包/串口命令审](./r05-deepen-007-review-log-secrets-capture-perm.md)
