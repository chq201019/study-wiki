---
title: "深化：联网任务 HardFault/竞态/栈溢出场景下的网络排错知识共享——自动化脚本与批处理"
description: "自动化脚本与批处理：围绕「联网任务 HardFault/竞态/栈溢出场景下的网络排错知识共享」补充联网任务 HardFault/竞态/栈溢出场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d16", "团队流程与治理", "rtos-net-crash", "topic/rtos"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d16-team-governance/r05-007-knowledge-sharing.md"
sources:
  - "ESP-IDF Fatal Errors 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Core Dump 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF FreeRTOS 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 看门狗文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "lwIP 2.1.x 官方文档 · https://www.nongnu.org/lwip/2_1_x/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 联网任务 HardFault/竞态/栈溢出场景下的网络排错知识共享——自动化脚本与批处理

「深化：联网任务 HardFault/竞态/栈溢出场景下的网络排错知识共享——自动化脚本与批处理」不假设读者已记住手册细节，因此把对象「联网任务 HardFault/竞态/栈溢出」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D16-deepen-007）。本页按自动化脚本与批处理组织：验收命令为 `python3 tools/case_check.py cases/wifi-201.md`，通过标准为「模板字段齐全」，核验日期 2026-12-16；算例口径种子 6863 示例：帧长 31 B、CRC16=0x601F、RSSI -83 dBm、退避 8 s、输入约 1583 token/输出约 263 token（示例单价折算 USD 0.00079）。

## 工程锚点表：深化：联网任务 HardFault/竞态…（D16-deepen-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 联网任务 HardFault/竞态/栈溢出 · 记录 D16-deepen-007 |
| 主题焦点 | 自动化脚本与批处理：围绕「联网任务 HardFault/竞态/栈溢出场景下的网络排错知识共享」补充联网任务 HardFault/竞态/栈溢出场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D16-deepen-007 |
| 关键参数/锚点 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… · 记录 D16-deepen-007 |
| 寄存器/环境/约束 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… · 记录 D16-deepen-007 |
| 主验证命令 | `python3 tools/case_check.py cases/wifi-201.md` · 记录 D16-deepen-007 |
| 验收指标 | 模板字段齐全 · 记录 D16-deepen-007 |
| 适用版本/核验日期 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…；核验日期：2026-12-16 · 记录 D16-deepen-007 |

## 协议参数与错误码速查：深化：联网任务 HardFault/竞态…（D16-deepen-007）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840 (Cortex-M4F, Zephyr)… | 页面对象 RTOS 网络崩溃（D16-deepen-007） |
| 关键参数与范围 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SWD J-Link/ST-Link、UART 日志、RTT、晶振、复位脚、电源纹波、看门狗喂狗点 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py monitor ; espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf ; xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled. ; Core 0 register dump: PC : 0x42012345 PS : 0x00060033 ; Backtrace:… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6863 示例：帧长 31 B、CRC16=0x601F、RSSI -83 dBm、退避 8 s、输入约 1583 token/输出约 263 token（示例单价折算 USD 0.00079） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-fatal；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D16-deepen-007 的版本、链接与复查周期 |

## 数据与来源事实（D16-deepen-007）

- **事实 1：** 每个案例记录现象/根因/证据/修复/复现命令/适用版本与日期，避免只写结论。（D16-deepen-007）
- **事实 2：** 脚本与模板集中版本管理，同事可复跑。（D16-deepen-007）
- **事实 3：** 错误/过时条目定期清理，标注 superseded。（D16-deepen-007）
- **事实 4：** 分享会/评审中抽查可复现性。（D16-deepen-007）
- **事实 5：** Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D16-deepen-007）
- **事实 6：** Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D16-deepen-007）
- **事实 7：** CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D16-deepen-007）
- **事实 8：** FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark 返回历史最小剩余栈（单位 StackType_t）。（D16-deepen-007）
- **事实 9：** 把验证有效的排错案例、脚本与命令沉淀到团队知识库：本页采用联网任务 HardFault/竞态/栈溢出作为落地对象，示例值均标注条件（D16-deepen-007）
- **事实 10：** 种子 6863 示例：帧长 31 B、CRC16=0x601F、RSSI -83 dBm、退避 8 s、输入约 1583 token/输出约 263 token（示例单价折算 USD 0.00079）（D16-deepen-007）

## 场景拆解与工程边界：深化：联网任务 HardFault/竞态…（D16-deepen-007）

「深化：联网任务 HardFault/竞态/栈溢出场景下的网络排错知识共享——自动化脚本与批处理」（D16-deepen-007）不假设读者记住手册细节，先把联网任务 HardFault/竞态/栈溢出的寄存器/协议字段与自动化脚本与批处理的观测点放到同一证据目录。（记录 S6863-7120/1） 事实依据来自 ESP-IDF Fatal Errors 文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…。（记录 S6863-7120/2）

记录 D16-deepen-007 的关键前提：入库并打标签（协议/芯片/错误码）；对应 S6863-7120 的证据文件。具体到 D16-deepen-007：脚本与模板集中版本管理，同事可复跑。（D16-deepen-007）。现场核对项（D16-deepen-007）：分享会/评审中抽查可复现性。（D16-deepen-007），同时保留 S6863-7120 的原始输出。

把上述事实落到联网任务 HardFault/竞态/栈溢出场景：Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐（补充：见「深化：联网任务 HardFault/竞态/栈溢出场景下的网络排错知识共享——自动化脚本与批处理」）。（D16-deepen-007），最终以 `python3 tools/case_check.py cases/wifi-201.md` 输出复核（D16-deepen-007 / S6863-7120）。结合联网任务 HardFault/竞态/栈溢出的现场条件，CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D16-deepen-007）；在 D16-deepen-007 中以 `python3 tools/case_check.py cases/wifi-201.md` 复验并登记 S6863-7120。示例值核对行（D16-deepen-007 / S6863-7120）：31 B、CRC16=0x601F、-83 dBm、退避 8 s、token 1583/263、费用 USD 0.00079。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 ESP-IDF Fatal Errors 文档的版本与访问日期（补充：见「深化：联网任务 HardFault/竞态/栈溢出场景下的网络排错知识共享——自动化脚本与批处理」）。（记录 S6863-7120/3） 完成后把本页 D16-deepen-007 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S6863-7120/4）

围绕 D16-deepen-007，把验证有效的排错案例、脚本与命令沉淀到团队知识库：本页采用联网任务 HardFault/竞态/栈溢出作为落地对象，示例值均标注条件（D16-deepen-007）；该条对应记录编号 S6863-7120。面向联网任务 HardFault/竞态/栈溢出的交叉验证：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程，与 S6863-7120 对应的日志/抓包时间窗一并归档（D16-deepen-007）。围绕 D16-deepen-007，panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs；该条对应记录编号 S6863-7120。本页 S6863-7120 复算样例：0x601F（CRC16）、31 B 载荷、-83 dBm、8 s、1583/263 token、USD 0.00079，记录于 D16-deepen-007。

D16-deepen-007 记录的对象为联网任务 HardFault/竞态/栈溢出，主验证命令 `python3 tools/case_check.py cases/wifi-201.md`；本文用自动化脚本与批处理组织事实、操作与反例，种子 6863 示例：帧长 31 B、CRC16=0x601F、RSSI -83 dBm、退避 8 s、输入约 1583 token/输出约 263 token（示例单价折算 USD 0.00079）。（记录 S6863-7120/5） 编号 S6863-7120（D16-deepen-007）的算例条件：CRC16=0x601F，帧长 31 B，信号 -83 dBm，重试退避 8 s，预算 1583+263 token（USD 0.00079）。记录 D16-deepen-007 的下一步：按 `python3 tools/case_check.py cases/wifi-201.md` 复跑并保存输出；若仍失败，把案例只写「重启解决」无根因写成最小反例。（记录 S6863-7120/6）

现场核对项（D16-deepen-007）：典型故障现象：HardFault 随机出现（网络负载高时），同时保留 S6863-7120 的原始输出。另一条可核验信息：典型故障现象：栈溢出覆盖相邻任务；它决定联网任务 HardFault/竞态/栈溢出的排错顺序与回退点（D16-deepen-007 / S6863-7120）。工作底稿里应保留这一条：日志样例：Core 0 register dump: PC : 0x42012345 PS : 0x00060033（D16-deepen-007 / S6863-7120）。

## 方法要点（8 条）（D16-deepen-007）

1. **范围与完成定义。** 处理「深化：联网任务 HardFault/竞态/栈溢出场景下的网络排错知识共享——自动化脚本与批处理」时先固定完成定义：以 `python3 tools/case_check.py cases/wifi-201.md` 复跑并满足「模板字段齐全」，改动范围限定在联网任务 HardFault/竞态/栈溢出，不顺手修改无关模块。记录 D16-deepen-007：对象联网任务 HardFault/竞态/栈溢出，方法自动化脚本与批处理，验收命令 `python3 tools/case_check.py cases/wifi-201.md`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF Fatal Errors 文档，噪声日志先裁剪并保留行号。本页输入标识 knowledge-sharing-automation，来源锚点 ESP-IDF Fatal Errors 文档，算例/预算种子 6863 示例：帧长 31 B、CRC16=0x601F、RSSI -83 dBm、退避 8 s、输入约 1583 token/输出约 263 token（示例单价折算 USD 0.00079）。
3. **事实参数与口径。** 参数与寄存器以 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE… 为准，写清单位、位宽与条件（如任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…）；涉及写 1 清除/只读位需回读确认。核验口径 D16-deepen-007：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…；寄存器/字段 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `python3 tools/case_check.py cases/wifi-201.md` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D16-deepen-007：先执行 `python3 tools/case_check.py cases/wifi-201.md` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D16-deepen-007）：模板字段齐全；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D16-deepen-007）：案例只写「重启解决」无根因；次级风险脚本依赖个人目录。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D16-deepen-007）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D16-deepen-007）：下次重跑 `python3 tools/case_check.py cases/wifi-201.md`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D16-deepen-007）

以下命令按联网任务 HardFault/竞态/栈溢出与自动化脚本与批处理的路径改写后执行，输出与版本需保存到证据目录（记录 D16-deepen-007）（补充：见「深化：联网任务 HardFault/竞态/栈溢出场景下的网络排错知识共享——自动化脚本与批处理」）。

```bash
python3 tools/case_check.py cases/wifi-201.md
grep -rn 'TODO\|待完善' knowledge/ | head
python3 tools/link_check.py knowledge/
idf.py monitor
espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf
# 证据保存与校验：种子 6863 示例：帧长 31 B、CRC16=0x601F、RSSI -83 dBm、退避 8 s、输入约 1583 token/输出约 263 token（示例单价折算 USD 0.00079）
sha256sum evidence_D16-deepen-007.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D16-deepen-007）

```json
{
  "topic": "knowledge-sharing",
  "domain": "rtos-net-crash",
  "steps": [
    "按模板提交案例。",
    "评审证据与可复现性。"
  ],
  "checks": [
    "模板字段齐全",
    "脚本可复跑",
    "标签/版本/日期完整"
  ],
  "source": "ESP-IDF Fatal Errors 文档",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D16-deepen-007）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：联网任务 HardFault/竞态…」核对：HardFault 随机出现 | 空指针/野指针/栈溢出/中断优先级违规 | CFSR/HFSR + addr2line + coredump | PC/LR 定位到具体函数且修复后复现 0 次 |
| 检查维度 2 | 「深化：联网任务 HardFault/竞态…」核对：任务卡死但 WDT 未触发 | 未订阅看门狗或喂狗点错误 | esp_task_wdt 状态 + 任务列表 | 阻塞任务超时触发 TWDT 并打印任务名 |
| 检查维度 3 | 「深化：联网任务 HardFault/竞态…」核对：栈溢出 | 任务栈过小或大数组在栈上 | uxTaskGetStackHighWaterMark + 栈溢出 hook | 所有任务水线 ≥25% 栈大小 |
| 检查维度 4 | 「深化：联网任务 HardFault/竞态…」核对：模板字段齐全 | 是否满足「模板字段齐全」 | 命令 `python3 tools/case_check.py cases… | 通过 / 需复核（D16-deepen-007） |
| 检查维度 5 | 「深化：联网任务 HardFault/竞态…」核对：脚本可复跑 | 是否满足「脚本可复跑」 | 命令 `python3 tools/case_check.py cases… | 通过 / 需复核（D16-deepen-007） |

## 时间窗口与预算（D16-deepen-007）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1583 token / 输出约 263 token | 按示例单价折算 USD 0.00079；种子 6863 示例：帧长 31 B、CRC16=0x601F、RSSI -83 dBm、退避 8 s、输入约 1583 token/输出约 263 token（示例单价折算 USD 0.00079） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -83 dBm，帧长 31 B，CRC16=0x601F | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D16-deepen-007 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D16-deepen-007）

- **误区 1：** 把「案例只写「重启解决」无根因」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D16-deepen-007）。纠正：脚本依赖个人目录（记录 D16-deepen-007）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Fatal Errors 文档的适用版本/章节需与联网任务 HardFault/竞态/栈溢出匹配（D16-deepen-007）。纠正：过时命令未标注（记录 D16-deepen-007）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖脚本依赖个人目录，必须保留失败输出与 diff（D16-deepen-007）。纠正：知识库无法检索（记录 D16-deepen-007）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6863 示例：帧长 31 B、CRC16=0x601F、RSSI -83 dBm、退避 8 s、输入约 1583 token/输出约 263 token（示例单价折算 USD 0.00079） 仅作口径说明，上板需仪器与环境记录（D16-deepen-007）。纠正：网络回调中阻塞/递归导致栈溢出（记录 D16-deepen-007）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D16-deepen-007）。纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D16-deepen-007）。

## 验收核对表（D16-deepen-007）

- [ ] 模板字段齐全（D16-deepen-007）
- [ ] 脚本可复跑（D16-deepen-007）
- [ ] 标签/版本/日期完整（D16-deepen-007）
- [ ] 季度复查记录（D16-deepen-007）
- [ ] 24 h 压力测试 0 HardFault（D16-deepen-007）
- [ ] 所有任务水线 ≥25%（D16-deepen-007）
- [ ] 已保存 `python3 tools/case_check.py cases/wifi-201.md` 的原始输出、退出码与版本/日期（2026-12-16）（D16-deepen-007）
- [ ] 已核对 ESP-IDF Fatal Errors 文档的适用版本/章节并标注来源（D16-deepen-007）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D16-deepen-007）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D16-deepen-007）

## 参考与互链（D16-deepen-007）

- 基础页：[r05-007-knowledge-sharing.md](r05-007-knowledge-sharing.md)
- 同模块关联：[r05-deepen-004-branch-worktree-policy-cross-tool.md](r05-deepen-004-branch-worktree-policy-cross-tool.md)
- 跨模块阅读 D19：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D18）：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)
- 跨模块入口（D01）：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)

## 来源与口径核对（D16-deepen-007）

以下来源用于「深化：联网任务 HardFault/竞态…」 口径核对（记录 D16-deepen-007），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「深化：联网任务 HardFault/竞态/栈溢出场景下的网络排错知识共享——自动化脚本与批处理」）。

- ESP-IDF Fatal Errors 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-007）
- ESP-IDF Core Dump 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-007）
- ESP-IDF FreeRTOS 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-007）
- ESP-IDF 看门狗文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-007）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-007）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-007）

---

**上一篇**：[调试任务分派与上下文交付：以太网 PHY 实战——弱网与并发压测](./r05-deepen-006-task-assignment-weaknet-stress.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[联网事故复盘——面向BLE GATT的操作与验收——团队交接与知识沉淀](./r05-deepen-008-incident-postmortem-handoff.md)
