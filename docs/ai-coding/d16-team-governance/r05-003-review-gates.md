---
title: "评审与合并门禁——面向RTOS 网络崩溃的操作与验收"
description: "定义代码评审、AI 预审与提交门禁，覆盖网络协议/安全/测试证据；结合联网任务 HardFault/竞态/栈溢出（ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) /…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d16", "团队流程与治理", "rtos-net-crash", "topic/rtos"]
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

# 评审与合并门禁——面向RTOS 网络崩溃的操作与验收

「评审与合并门禁——面向RTOS 网络崩溃的操作与验收」不假设读者已记住手册细节，因此把对象「联网任务 HardFault/竞态/栈溢出」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D16-new-003）。本页按评审与合并门禁组织：验收命令为 `git diff --check && pytest -q`，通过标准为「必过检查全部生效」，核验日期 2026-12-16；算例口径种子 6462 示例：帧长 110 B、CRC16=0xC1DE、RSSI -67 dBm、退避 4 s、输入约 1182 token/输出约 342 token（示例单价折算 USD 0.000765）。

## 工程锚点表：评审与合并门禁——面向RTOS…（D16-new-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 联网任务 HardFault/竞态/栈溢出 · 记录 D16-new-003 |
| 主题焦点 | 定义代码评审、AI 预审与提交门禁，覆盖网络协议/安全/测试证据；结合联网任务 HardFault/竞态/栈溢出（ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4… · 记录 D16-new-003 |
| 关键参数/锚点 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… · 记录 D16-new-003 |
| 寄存器/环境/约束 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… · 记录 D16-new-003 |
| 主验证命令 | `git diff --check && pytest -q` · 记录 D16-new-003 |
| 验收指标 | 必过检查全部生效 · 记录 D16-new-003 |
| 适用版本/核验日期 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…；核验日期：2026-12-16 · 记录 D16-new-003 |

## 协议字段与现象速查：评审与合并门禁——面向RTOS…（D16-new-003）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840 (Cortex-M4F, Zephyr)… | 页面对象 RTOS 网络崩溃（D16-new-003） |
| 关键参数与范围 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SWD J-Link/ST-Link、UART 日志、RTT、晶振、复位脚、电源纹波、看门狗喂狗点 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py monitor ; espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf ; xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled. ; Core 0 register dump: PC : 0x42012345 PS : 0x00060033 ; Backtrace:… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6462 示例：帧长 110 B、CRC16=0xC1DE、RSSI -67 dBm、退避 4 s、输入约 1182 token/输出约 342 token（示例单价折算 USD 0.000765） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-fatal；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D16-new-003 的版本、链接与复查周期 |

## 10 条具体事实（D16-new-003）

- **事实 1：** 合并前必须：CI 通过（单测/静态检查/pre_mdx/链接）、至少 1 名人工批准、协议/安全变更需领域 reviewer。（D16-new-003）
- **事实 2：** AI 预审结果仅作线索，需人工确认；阻断问题不可豁免除非记录风险与期限。（D16-new-003）
- **事实 3：** 网络相关变更附抓包/测试证据或本机复现日志。（D16-new-003）
- **事实 4：** 大变更拆分，提交信息关联需求/缺陷编号。（D16-new-003）
- **事实 5：** Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D16-new-003）
- **事实 6：** Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D16-new-003）
- **事实 7：** CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D16-new-003）
- **事实 8：** FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark 返回历史最小剩余栈（单位 StackType_t）。（D16-new-003）
- **事实 9：** 定义代码评审、AI 预审与提交门禁，覆盖网络协议/安全/测试证据：本页采用联网任务 HardFault/竞态/栈溢出作为落地对象，示例值均标注条件（D16-new-003）
- **事实 10：** 种子 6462 示例：帧长 110 B、CRC16=0xC1DE、RSSI -67 dBm、退避 4 s、输入约 1182 token/输出约 342 token（示例单价折算 USD 0.000765）（D16-new-003）

## 对象拆解与边界：评审与合并门禁——面向RTOS…（D16-new-003）

「评审与合并门禁——面向RTOS 网络崩溃的操作与验收」是 D16-new-003 的核心记录：对象联网任务 HardFault/竞态/栈溢出，方法评审与合并门禁，所有数值均标注来源/测试条件，种子 6462 示例：帧长 110 B、CRC16=0xC1DE、RSSI -67 dBm、退避 4 s、输入约 1182 token/输出约 342 token（示例单价折算 USD 0.000765）。（记录 S6462-7683/1） 事实依据来自 ESP-IDF Fatal Errors 文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…。（记录 S6462-7683/2）

把以下内容写入 D16-new-003 的复现记录：CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D16-new-003）（S6462-7683）。围绕 D16-new-003，定义代码评审、AI 预审与提交门禁，覆盖网络协议/安全/测试证据：本页采用联网任务 HardFault/竞态/栈溢出作为落地对象，示例值均标注条件（D16-new-003）；该条对应记录编号 S6462-7683。现场记录要点：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程；填写时附上 D16-new-003 与编号 S6462-7683。

从联网任务 HardFault/竞态/栈溢出的观测点出发，Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED；ESP32 异常打印 PC/EXCVADDR/Backtrace；D16-new-003 的复跑结果记入 S6462-7683。结合联网任务 HardFault/竞态/栈溢出的现场条件，J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计；在 D16-new-003 中以 `git diff --check && pytest -q` 复验并登记 S6462-7683。记录 D16-new-003/S6462-7683 的示例参数：110 B 帧、0xC1DE 校验、-67 dBm、4 s 退避、1182/342 token（USD 0.000765）（补充：见「评审与合并门禁——面向RTOS 网络崩溃的操作与验收」）。

如果 ESP-IDF Fatal Errors 文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「评审与合并门禁——面向RTOS 网络崩溃的操作与验收」）。（记录 S6462-7683/3） 最终交付包含：证据包、命令记录、种子 6462 示例：帧长 110 B、CRC16=0xC1DE、RSSI -67 dBm、退避 4 s、输入约 1182 token/输出约 342 token（示例单价折算 USD 0.000765） 的预算说明、风险清单与验收签字。（记录 S6462-7683/4）

在 D16-new-003 的核查（编号 S6462-7683）中，典型故障现象：任务卡死但看门狗未触发。在联网任务 HardFault/竞态/栈溢出任务里，日志样例：Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled.，随后用 D16-new-003/S6462-7683 的记录对照预期。本页证据要求写明：日志样例：Backtrace: 0x42012345:0x3fc91234 0x4200abcd:0x3fc91260，并据此记录 S6462-7683。记录 D16-new-003/S6462-7683 的示例参数：110 B 帧、0xC1DE 校验、-67 dBm、4 s 退避、1182/342 token（USD 0.000765）（补充：见「评审与合并门禁——面向RTOS 网络崩溃的操作与验收」）。

页面 D16-new-003 以联网任务 HardFault/竞态/栈溢出为中心，不做范围外改动；主线评审与合并门禁，种子 6462 示例：帧长 110 B、CRC16=0xC1DE、RSSI -67 dBm、退避 4 s、输入约 1182 token/输出约 342 token（示例单价折算 USD 0.000765）。（记录 S6462-7683/5） 本页 D16-new-003 的种子算例（S6462-7683）：帧长 110 B、CRC16=0xC1DE、RSSI -67 dBm、退避 4 s、输入约 1182 token/输出约 342 token（USD 0.000765）。完成后把本页 D16-new-003 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S6462-7683/6）

检查 D16-new-003 时不要漏掉：配置 CI 必过检查与分支保护；把它对应到编号 S6462-7683 的命令输出。针对评审与合并门禁的落地：测试故意失败/缺证据的合并是否被阻止；把 D16-new-003 的判定结果写入 S6462-7683。对 D16-new-003 而言，AI 预审结果仅作线索，需人工确认；阻断问题不可豁免除非记录风险与期限。（D16-new-003），这是后续判定与回归的依据（S6462-7683）。

## 交付要点（8 条）（D16-new-003）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `git diff --check && pytest -q` 的退出码/摘要，再决定是否修改配置或代码。记录 D16-new-003：对象联网任务 HardFault/竞态/栈溢出，方法评审与合并门禁，验收命令 `git diff --check && pytest -q`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 review-gates，来源锚点 ESP-IDF Fatal Errors 文档，算例/预算种子 6462 示例：帧长 110 B、CRC16=0xC1DE、RSSI -67 dBm、退避 4 s、输入约 1182 token/输出约 342 token（示例单价折算 USD 0.000765）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 6462 示例：帧长 110 B、CRC16=0xC1DE、RSSI -67 dBm、退避 4 s、输入约 1182 token/输出约 342 token（示例单价折算 USD 0.000765） 仅用于说明计算口径。核验口径 D16-new-003：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…；寄存器/字段 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `git diff --check && pytest -q` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D16-new-003：先执行 `git diff --check && pytest -q` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D16-new-003）：必过检查全部生效；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：用 --no-verify 绕过 hooks；次级风险：AI 预审当人工批准。两者都应写成反例/失败注入并加入回归集。反例记录（D16-new-003）：用 --no-verify 绕过 hooks；次级风险 AI 预审当人工批准。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D16-new-003）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D16-new-003）：下次重跑 `git diff --check && pytest -q`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D16-new-003）

以下命令按联网任务 HardFault/竞态/栈溢出与评审与合并门禁的路径改写后执行，输出与版本需保存到证据目录（记录 D16-new-003）。

```bash
git diff --check && pytest -q
node scripts/pre_mdx.mjs  # 文档变更时
git log --merges --since=2026-12-01 | head
idf.py monitor
espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf
# 证据保存与校验：种子 6462 示例：帧长 110 B、CRC16=0xC1DE、RSSI -67 dBm、退避 4 s、输入约 1182 token/输出约 342 token（示例单价折算 USD 0.000765）
sha256sum evidence_D16-new-003.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D16-new-003）

```json
{
  "topic": "review-gates",
  "domain": "rtos-net-crash",
  "steps": [
    "配置 CI 必过检查与分支保护。",
    "定义 reviewer 规则与证据要求。"
  ],
  "checks": [
    "必过检查全部生效",
    "豁免有记录/期限",
    "误报率可接受"
  ],
  "source": "ESP-IDF Fatal Errors 文档",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D16-new-003）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「评审与合并门禁——面向RTOS 网络崩溃的操作与验收」核对：HardFault 随机出现 | 空指针/野指针/栈溢出/中断优先级违规 | CFSR/HFSR + addr2line + coredump | PC/LR 定位到具体函数且修复后复现 0 次 |
| 检查维度 2 | 「评审与合并门禁——面向RTOS 网络崩溃的操作与验收」核对：任务卡死但 WDT 未触发 | 未订阅看门狗或喂狗点错误 | esp_task_wdt 状态 + 任务列表 | 阻塞任务超时触发 TWDT 并打印任务名 |
| 检查维度 3 | 「评审与合并门禁——面向RTOS 网络崩溃的操作与验收」核对：栈溢出 | 任务栈过小或大数组在栈上 | uxTaskGetStackHighWaterMark + 栈溢出 hook | 所有任务水线 ≥25% 栈大小 |
| 检查维度 4 | 「评审与合并门禁——面向RTOS 网络崩溃的操作与验收」核对：必过检查全部生效 | 是否满足「必过检查全部生效」 | 命令 `git diff --check && pytest -q` 输出/日志 | 通过 / 需复核（D16-new-003） |
| 检查维度 5 | 「评审与合并门禁——面向RTOS 网络崩溃的操作与验收」核对：豁免有记录/期限 | 是否满足「豁免有记录/期限」 | 命令 `git diff --check && pytest -q` 输出/日志 | 通过 / 需复核（D16-new-003） |

## 时间窗口与预算（D16-new-003）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1182 token / 输出约 342 token | 按示例单价折算 USD 0.000765；种子 6462 示例：帧长 110 B、CRC16=0xC1DE、RSSI -67 dBm、退避 4 s、输入约 1182 token/输出约 342 token（示例单价折算 USD 0.000765） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -67 dBm，帧长 110 B，CRC16=0xC1DE | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D16-new-003 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D16-new-003）

- **误区 1：** 把「用 --no-verify 绕过 hooks」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D16-new-003）。纠正：AI 预审当人工批准（记录 D16-new-003）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Fatal Errors 文档的适用版本/章节需与联网任务 HardFault/竞态/栈溢出匹配（D16-new-003）。纠正：缺少测试/证据仍合并（记录 D16-new-003）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 AI 预审当人工批准，必须保留失败输出与 diff（D16-new-003）。纠正：门禁过多导致普遍绕过（记录 D16-new-003）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6462 示例：帧长 110 B、CRC16=0xC1DE、RSSI -67 dBm、退避 4 s、输入约 1182 token/输出约 342 token（示例单价折算 USD 0.000765） 仅作口径说明，上板需仪器与环境记录（D16-new-003）。纠正：网络回调中阻塞/递归导致栈溢出（记录 D16-new-003）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D16-new-003）。纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D16-new-003）。

## 交付前自查（D16-new-003）

- [ ] 必过检查全部生效（D16-new-003）
- [ ] 豁免有记录/期限（D16-new-003）
- [ ] 误报率可接受（D16-new-003）
- [ ] 证据随变更归档（D16-new-003）
- [ ] 24 h 压力测试 0 HardFault（D16-new-003）
- [ ] 所有任务水线 ≥25%（D16-new-003）
- [ ] 已保存 `git diff --check && pytest -q` 的原始输出、退出码与版本/日期（2026-12-16）（D16-new-003）
- [ ] 已核对 ESP-IDF Fatal Errors 文档的适用版本/章节并标注来源（D16-new-003）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D16-new-003）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D16-new-003）

## 相关条目（D16-new-003）

- 配套深化页：[r05-deepen-003-review-gates-upgrade-regression.md](r05-deepen-003-review-gates-upgrade-regression.md)
- 同模块关联：[r05-006-task-assignment.md](r05-006-task-assignment.md)
- 跨模块阅读 D19：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D18）：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)
- 跨模块入口（D01）：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)

## 来源与口径核对（D16-new-003）

以下来源用于「评审与合并门禁——面向RTOS 网络崩溃的操作与验收」 口径核对（记录 D16-new-003），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Fatal Errors 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-003）
- ESP-IDF Core Dump 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-003）
- ESP-IDF FreeRTOS 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-003）
- ESP-IDF 看门狗文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-003）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-003）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-003）

---

**上一篇**：[以太网 PHY/RJ45 链路与 RMII场景下的抓包数据管理](./r05-002-pcap-data-management.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：分支与 Worktree 协作策略（BLE GATT）](./r05-004-branch-worktree-policy.md)
