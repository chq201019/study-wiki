---
title: "评测回归门禁：RTOS 网络崩溃 R05 实战"
description: "将评测集与基线指标接入变更门禁，防止提示/模型/工具有更新退化；结合 联网任务 HardFault/竞态/栈溢出（ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) /…（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d19", "round/r05", "评测与持续改进", "新写", "rtos-net-crash", "topic/rtos"]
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

# 评测回归门禁：RTOS 网络崩溃 R05 实战

「评测回归门禁：RTOS 网络崩溃 R05 实战」不假设读者已记住手册细节，因此把对象「联网任务 HardFault/竞态/栈溢出」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D19-new-006）。 本页按 评测回归门禁 组织：验收命令为 `python3 tools/eval_gate.py --baseline baseline.json --current …`，通过标准为「指标/版本/种子记录」，核验日期 2026-12-16；算例口径 种子 9780 示例：帧长 68 B、CRC16=0xFDF4、RSSI -85 dBm、退避 1 s、输入约 1700 token/输出约 300 token（示例单价折算 USD 0.00087）。

## 本页信息卡：评测回归门禁：RTOS 网络崩溃 R05…（D19-new-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 联网任务 HardFault/竞态/栈溢出 · 记录 D19-new-006 |
| 主题焦点 | 将评测集与基线指标接入变更门禁，防止提示/模型/工具有更新退化；结合 联网任务 HardFault/竞态/栈溢出（ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4… · 记录 D19-new-006 |
| 关键参数/锚点 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… · 记录 D19-new-006 |
| 寄存器/环境/约束 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… · 记录 D19-new-006 |
| 主验证命令 | `python3 tools/eval_gate.py --baseline baseline.json --current …` · 记录 D19-new-006 |
| 验收指标 | 指标/版本/种子记录 · 记录 D19-new-006 |
| 适用版本/核验日期 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…；核验日期：2026-12-16 · 记录 D19-new-006 |

## 寄存器与命令速查：评测回归门禁：RTOS 网络崩溃 R05…（D19-new-006）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840 (Cortex-M4F, Zephyr)… | 页面对象 RTOS 网络崩溃（D19-new-006） |
| 关键参数与范围 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SWD J-Link/ST-Link、UART 日志、RTT、晶振、复位脚、电源纹波、看门狗喂狗点 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py monitor ; espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf ; xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled. ; Core 0 register dump: PC : 0x42012345 PS : 0x00060033 ; Backtrace:… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 9780 示例：帧长 68 B、CRC16=0xFDF4、RSSI -85 dBm、退避 1 s、输入约 1700 token/输出约 300 token（示例单价折算 USD 0.00087） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-fatal；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D19-new-006 的版本、链接与复查周期 |

## 本页事实清单（D19-new-006）

- **事实 1：** 每次提示/模型/工具/知识库变更跑固定评测集，对比基线指标与阈值。（D19-new-006）
- **事实 2：** 退化超过阈值（如成功率 -3%）阻断发布并输出差异样本。（D19-new-006）
- **事实 3：** 评测运行记录模型版本、温度、工具版本与随机种子。（D19-new-006）
- **事实 4：** 允许人工豁免但需记录原因与到期时间。（D19-new-006）
- **事实 5：** Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D19-new-006）
- **事实 6：** Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D19-new-006）
- **事实 7：** CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D19-new-006）
- **事实 8：** FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark() 返回历史最小剩余栈（单位 StackType_t）。（D19-new-006）
- **事实 9：** 将评测集与基线指标接入变更门禁，防止提示/模型/工具有更新退化：本页采用 联网任务 HardFault/竞态/栈溢出 作为落地对象，示例值均标注条件（D19-new-006）
- **事实 10：** 种子 9780 示例：帧长 68 B、CRC16=0xFDF4、RSSI -85 dBm、退避 1 s、输入约 1700 token/输出约 300 token（示例单价折算 USD 0.00087）（D19-new-006）

## 对象拆解与边界：评测回归门禁：RTOS 网络崩溃 R05…（D19-new-006）

页面 D19-new-006 以 联网任务 HardFault/竞态/栈溢出 为中心，不做范围外改动；主线 评测回归门禁，种子 9780 示例：帧长 68 B、CRC16=0xFDF4、RSSI -85 dBm、退避 1 s、输入约 1700 token/输出约 300 token（示例单价折算 USD 0.00087）。（记录 S9780-5230/1） 执行顺序采用单变量：先记录基线 `python3 tools/eval_gate.py --baseline baseline.json --current …`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S9780-5230/2）

复核清单第 D19-new-006 项：典型故障现象：任务卡死但看门狗未触发（编号 S9780-5230）。 复核 D19-new-006 时逐字确认：日志样例：Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled.（S9780-5230）。 在 D19-new-006 的证据表中补一行：日志样例：Backtrace: 0x42012345:0x3fc91234 0x4200abcd:0x3fc91260（编号 S9780-5230）。

结合 评测回归门禁，配置 CI 评测作业与基线；若与预期不符，按 S9780-5230 回到原始证据定位（D19-new-006）。 从 联网任务 HardFault/竞态/栈溢出 的观测点出发，退化超过阈值（如成功率 -3%）阻断发布并输出差异样本。（D19-new-006）；D19-new-006 的复跑结果记入 S9780-5230。 本页 D19-new-006 的种子算例（S9780-5230）：帧长 68 B、CRC16=0xFDF4、RSSI -85 dBm、退避 1 s、输入约 1700 token/输出约 300 token（USD 0.00087）。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「评测回归门禁：RTOS 网络崩溃 R05 实战」）。（记录 S9780-5230/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S9780-5230/4）

把以下内容写入 D19-new-006 的复现记录：允许人工豁免但需记录原因与到期时间。（D19-new-006）（S9780-5230）。 另一条可核验信息：Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D19-new-006）；它决定 联网任务 HardFault/竞态/栈溢出 的排错顺序与回退点（D19-new-006 / S9780-5230）（补充：见「评测回归门禁：RTOS 网络崩溃 R05 实战」）。 现场核对项（D19-new-006）：FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark() 返回历史最小剩余栈（单位 StackType_t）（补充：见「评测回归门禁：RTOS 网络崩溃 R05 实战」）。（D19-new-006），同时保留 S9780-5230 的原始输出。 编号 S9780-5230（D19-new-006）的算例条件：CRC16=0xFDF4，帧长 68 B，信号 -85 dBm，重试退避 1 s，预算 1700+300 token（USD 0.00087）。

面向 联网任务 HardFault/竞态/栈溢出 的「评测回归门禁：RTOS 网络崩溃 R05 实战」（D19-new-006）：先列 评测回归门禁 的输入/输出与判定阈值，再运行 `python3 tools/eval_gate.py --baseline baseline.json --current …` 对照结果。（记录 S9780-5230/5） 编号 S9780-5230（D19-new-006）的算例条件：CRC16=0xFDF4，帧长 68 B，信号 -85 dBm，重试退避 1 s，预算 1700+300 token（USD 0.00087）。 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「评测回归门禁：RTOS 网络崩溃 R05 实战」）。（记录 S9780-5230/6）

将 种子 9780 示例：帧长 68 B、CRC16=0xFDF4、RSSI -85 dBm、退避 1 s、输入约 1700 token/输出约 300 token（示例单价折算 USD 0.00087）（D19-new-006） 列为 D19-new-006 的必填证据（编号 S9780-5230）。 结合 联网任务 HardFault/竞态/栈溢出 的现场条件，Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED；ESP32 异常打印 PC/EXCVADDR/Backtrace；在 D19-new-006 中以 `python3 tools/eval_gate.py --baseline baseline.json --current …` 复验并登记 S9780-5230。 复核 D19-new-006 时逐字确认：J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计（S9780-5230）。

## 核心操作要点（8 条）（D19-new-006）

1. **范围与完成定义。** 「评测回归门禁：RTOS 网络崩溃 R05 实战」的第一约束是边界：对象 联网任务 HardFault/竞态/栈溢出，方法 评测回归门禁，禁止把示例值当实测，任何范围外优化另立任务。 记录 D19-new-006：对象 联网任务 HardFault/竞态/栈溢出，方法 评测回归门禁，验收命令 `python3 tools/eval_gate.py --baseline baseline.json --current …`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。 本页输入标识 eval-regression，来源锚点 ESP-IDF Fatal Errors 文档，算例/预算 种子 9780 示例：帧长 68 B、CRC16=0xFDF4、RSSI -85 dBm、退避 1 s、输入约 1700 token/输出约 300 token（示例单价折算 USD 0.00087）。
3. **事实参数与口径。** 参数与寄存器以 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE… 为准，写清单位、位宽与条件（如 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…）；涉及写 1 清除/只读位需回读确认。 核验口径 D19-new-006：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…；寄存器/字段 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `python3 tools/eval_gate.py --baseline baseline.json --current …` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。 步骤记录 D19-new-006：先执行 `python3 tools/eval_gate.py --baseline baseline.json --current …` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。 通过标准（D19-new-006）：指标/版本/种子记录；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。 反例记录（D19-new-006）：评测不稳定导致误报；次级风险 基线过期不更新。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。 边界记录（D19-new-006）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。 复查安排（D19-new-006）：下次重跑 `python3 tools/eval_gate.py --baseline baseline.json --current …`，更新来源日期与遗留项清单。

## 可执行示例与模板（D19-new-006）

以下命令按 联网任务 HardFault/竞态/栈溢出 与 评测回归门禁 的路径改写后执行，输出与版本需保存到证据目录（记录 D19-new-006）。

```bash
python3 tools/eval_gate.py --baseline baseline.json --current current.json --max-drop 0.03
python3 tools/eval_diff.py baseline.json current.json
git rev-parse HEAD > eval_run_meta.txt
idf.py monitor
espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf
# 证据保存与校验：种子 9780 示例：帧长 68 B、CRC16=0xFDF4、RSSI -85 dBm、退避 1 s、输入约 1700 token/输出约 300 token（示例单价折算 USD 0.00087）
sha256sum evidence_D19-new-006.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D19-new-006）

```json
{
  "topic": "eval-regression",
  "domain": "rtos-net-crash",
  "steps": [
    "确定关键指标与阈值。",
    "配置 CI 评测作业与基线。"
  ],
  "checks": [
    "指标/版本/种子记录",
    "退化可阻断",
    "豁免有期"
  ],
  "source": "ESP-IDF Fatal Errors 文档",
  "verified_at": "2026-12-16"
}
```

## 风险与证据矩阵（D19-new-006）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「评测回归门禁：RTOS 网络崩溃 R05 实战」核对：HardFault 随机出现 | 空指针/野指针/栈溢出/中断优先级违规 | CFSR/HFSR + addr2line + coredump | PC/LR 定位到具体函数且修复后复现 0 次 |
| 检查维度 2 | 「评测回归门禁：RTOS 网络崩溃 R05 实战」核对：任务卡死但 WDT 未触发 | 未订阅看门狗或喂狗点错误 | esp_task_wdt 状态 + 任务列表 | 阻塞任务超时触发 TWDT 并打印任务名 |
| 检查维度 3 | 「评测回归门禁：RTOS 网络崩溃 R05 实战」核对：栈溢出 | 任务栈过小或大数组在栈上 | uxTaskGetStackHighWaterMark + 栈溢出 hook | 所有任务水线 ≥25% 栈大小 |
| 检查维度 4 | 「评测回归门禁：RTOS 网络崩溃 R05 实战」核对：指标/版本/种子记录 | 是否满足「指标/版本/种子记录」 | 命令 `python3 tools/eval_gate.py --baseline… | 通过 / 需复核（D19-new-006） |
| 检查维度 5 | 「评测回归门禁：RTOS 网络崩溃 R05 实战」核对：退化可阻断 | 是否满足「退化可阻断」 | 命令 `python3 tools/eval_gate.py --baseline… | 通过 / 需复核（D19-new-006） |

## 时间窗口与预算（D19-new-006）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1700 token / 输出约 300 token | 按示例单价折算 USD 0.00087；种子 9780 示例：帧长 68 B、CRC16=0xFDF4、RSSI -85 dBm、退避 1 s、输入约 1700 token/输出约 300 token（示例单价折算 USD 0.00087） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -85 dBm，帧长 68 B，CRC16=0xFDF4 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D19-new-006 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D19-new-006）

- **误区 1：** 把「评测不稳定导致误报」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D19-new-006）。 纠正：基线过期不更新（记录 D19-new-006）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Fatal Errors 文档 的适用版本/章节需与 联网任务 HardFault/竞态/栈溢出 匹配（D19-new-006）。 纠正：豁免滥用（记录 D19-new-006）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 基线过期不更新，必须保留失败输出与 diff（D19-new-006）。 纠正：只跑子集掩盖退化（记录 D19-new-006）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 9780 示例：帧长 68 B、CRC16=0xFDF4、RSSI -85 dBm、退避 1 s、输入约 1700 token/输出约 300 token（示例单价折算 USD 0.00087） 仅作口径说明，上板需仪器与环境记录（D19-new-006）。 纠正：网络回调中阻塞/递归导致栈溢出（记录 D19-new-006）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D19-new-006）。 纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D19-new-006）。

## 验收核对表（D19-new-006）

- [ ] 指标/版本/种子记录（D19-new-006）
- [ ] 退化可阻断（D19-new-006）
- [ ] 豁免有期（D19-new-006）
- [ ] 评测集定期更新（D19-new-006）
- [ ] 24 h 压力测试 0 HardFault（D19-new-006）
- [ ] 所有任务水线 ≥25%（D19-new-006）
- [ ] 已保存 `python3 tools/eval_gate.py --baseline baseline.json --current …` 的原始输出、退出码与版本/日期（2026-12-16…（D19-new-006）
- [ ] 已核对 ESP-IDF Fatal Errors 文档 的适用版本/章节并标注来源（D19-new-006）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D19-new-006）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D19-new-006）

## 相关条目（D19-new-006）

- R05 配套深化页：[r05-deepen-006-eval-regression-egress-offline.md](r05-deepen-006-eval-regression-egress-offline.md)
- 同模块关联：[r05-007-eval-quality-metrics.md](r05-007-eval-quality-metrics.md)
- 跨模块阅读 D02：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D01）：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)

## 来源与核验日期（D19-new-006）

以下来源用于「评测回归门禁：RTOS 网络崩溃 R05 实战」R05 口径核对（记录 D19-new-006），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Fatal Errors 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-006）
- ESP-IDF Core Dump 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-006）
- ESP-IDF FreeRTOS 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-006）
- ESP-IDF 看门狗文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-006）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-006）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-006）
