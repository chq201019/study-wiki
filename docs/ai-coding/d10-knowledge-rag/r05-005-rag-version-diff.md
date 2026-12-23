---
title: "RTOS 网络崩溃项目版本差异知识库指南"
description: "维护 SDK/协议/工具版本差异文档，支持按版本对比迁移要点；结合联网任务 HardFault/竞态/栈溢出（ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) /…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d10", "知识库与 RAG", "rtos-net-crash", "topic/rtos"]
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

# RTOS 网络崩溃项目版本差异知识库指南

「RTOS 网络崩溃项目版本差异知识库指南」不假设读者已记住手册细节，因此把对象「联网任务 HardFault/竞态/栈溢出」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D10-new-005）。本页按版本差异知识库组织：验收命令为 `python3 tools/verdiff.py query --component esp-idf --from v5.1…`，通过标准为「条目含版本范围/来源/日期」，核验日期 2026-12-16；算例口径种子 602 示例：帧长 10 B、CRC16=0x2A3A、RSSI -92 dBm、退避 4 s、输入约 922 token/输出约 242 token（示例单价折算 USD 0.000567）。

## 输入与约束锚点：RTOS 网络崩溃项目版本差异知识库指南（D10-new-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 联网任务 HardFault/竞态/栈溢出 · 记录 D10-new-005 |
| 主题焦点 | 维护 SDK/协议/工具版本差异文档，支持按版本对比迁移要点；结合联网任务 HardFault/竞态/栈溢出（ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4… · 记录 D10-new-005 |
| 关键参数/锚点 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… · 记录 D10-new-005 |
| 寄存器/环境/约束 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… · 记录 D10-new-005 |
| 主验证命令 | `python3 tools/verdiff.py query --component esp-idf --from v5.1…` · 记录 D10-new-005 |
| 验收指标 | 条目含版本范围/来源/日期 · 记录 D10-new-005 |
| 适用版本/核验日期 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…；核验日期：2026-12-16 · 记录 D10-new-005 |

## 故障现象与参数对照：RTOS 网络崩溃项目版本差异知识库指南（D10-new-005）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840 (Cortex-M4F, Zephyr)… | 页面对象 RTOS 网络崩溃（D10-new-005） |
| 关键参数与范围 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SWD J-Link/ST-Link、UART 日志、RTT、晶振、复位脚、电源纹波、看门狗喂狗点 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py monitor ; espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf ; xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled. ; Core 0 register dump: PC : 0x42012345 PS : 0x00060033 ; Backtrace:… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 602 示例：帧长 10 B、CRC16=0x2A3A、RSSI -92 dBm、退避 4 s、输入约 922 token/输出约 242 token（示例单价折算 USD 0.000567） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-fatal；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D10-new-005 的版本、链接与复查周期 |

## 10 条具体事实（D10-new-005）

- **事实 1：** 每个版本条目记录发布日期、变更点、破坏性变更、迁移步骤与官方链接。（D10-new-005）
- **事实 2：** 按组件（ESP-IDF、LwIP、mbedTLS、Android/Matter 等）分别建索引和标签。（D10-new-005）
- **事实 3：** 检索结果同时返回适用版本范围与已弃用提示。（D10-new-005）
- **事实 4：** 版本差异结论需配可复现验证命令（编译/测试/抓包）。（D10-new-005）
- **事实 5：** Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D10-new-005）
- **事实 6：** Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D10-new-005）
- **事实 7：** CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D10-new-005）
- **事实 8：** FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark 返回历史最小剩余栈（单位 StackType_t）。（D10-new-005）
- **事实 9：** 维护 SDK/协议/工具版本差异文档，支持按版本对比迁移要点：本页采用联网任务 HardFault/竞态/栈溢出作为落地对象，示例值均标注条件（D10-new-005）
- **事实 10：** 种子 602 示例：帧长 10 B、CRC16=0x2A3A、RSSI -92 dBm、退避 4 s、输入约 922 token/输出约 242 token（示例单价折算 USD 0.000567）（D10-new-005）

## 场景说明与限制条件：RTOS 网络崩溃项目版本差异知识库指南（D10-new-005）

对「RTOS 网络崩溃项目版本差异知识库指南」而言（D10-new-005），最省时间的顺序是先核对任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…，再按版本差异知识库执行并保留 `python3 tools/verdiff.py query --component esp-idf --from v5.1…` 的原始输出。（记录 S0602-8742/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 ESP-IDF Fatal Errors 文档的版本与访问日期。（记录 S0602-8742/2）

复核清单第 D10-new-005 项：检索结果同时返回适用版本范围与已弃用提示。（D10-new-005）（编号 S0602-8742）（补充：见「RTOS 网络崩溃项目版本差异知识库指南」）。工作底稿里应保留这一条：Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐（补充：见「RTOS 网络崩溃项目版本差异知识库指南」）。（D10-new-005）（D10-new-005 / S0602-8742）。在 D10-new-005 的证据表中补一行：CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D10-new-005）（编号 S0602-8742）（补充：见「RTOS 网络崩溃项目版本差异知识库指南」）。

把上述事实落到联网任务 HardFault/竞态/栈溢出场景：FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark 返回历史最小剩余栈（单位 StackType_t）。（D10-new-005），最终以 `python3 tools/verdiff.py query --component esp-idf --from v5.1…` 输出复核（D10-new-005 / S0602-8742）。另一条可核验信息：种子 602 示例：帧长 10 B、CRC16=0x2A3A、RSSI -92 dBm、退避 4 s、输入约 922 token/输出约 242 token（示例单价折算 USD 0.000567）（D10-new-005）；它决定联网任务 HardFault/竞态/栈溢出的排错顺序与回退点（D10-new-005 / S0602-8742）。对 D10-new-005 的预算口径（S0602-8742）：输入 922 token、输出 242 token、折算 USD 0.000567；伴随 0x2A3A/10 B/-92 dBm/4 s 的复算参数（补充：见「RTOS 网络崩溃项目版本差异知识库指南」）。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「RTOS 网络崩溃项目版本差异知识库指南」）。（记录 S0602-8742/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S0602-8742/4）

围绕 D10-new-005，Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED；ESP32 异常打印 PC/EXCVADDR/Backtrace；该条对应记录编号 S0602-8742。从风险控制角度，J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计；在 D10-new-005 中把它写成失败注入或回归用例（S0602-8742）。具体到 D10-new-005：典型故障现象：任务卡死但看门狗未触发。对 D10-new-005 的预算口径（S0602-8742）：输入 922 token、输出 242 token、折算 USD 0.000567；伴随 0x2A3A/10 B/-92 dBm/4 s 的复算参数（补充：见「RTOS 网络崩溃项目版本差异知识库指南」）。

本页 D10-new-005 处理「RTOS 网络崩溃项目版本差异知识库指南」，对象锁定为联网任务 HardFault/竞态/栈溢出，方法以版本差异知识库为主线，先固定种子 602 示例：帧长 10 B、CRC16=0x2A3A、RSSI -92 dBm、退避 4 s、输入约 922 token/输出约 242 token（示例单价折算 USD 0.000567）。（记录 S0602-8742/5） 记录 D10-new-005/S0602-8742 的示例参数：10 B 帧、0x2A3A 校验、-92 dBm、4 s 退避、922/242 token（USD 0.000567）。记录 D10-new-005 的下一步：按 `python3 tools/verdiff.py query --component esp-idf --from v5.1…` 复跑并保存输出；若仍失败，把把 latest 当固定版本写成最小反例。（记录 S0602-8742/6）

现场记录要点：日志样例：Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled.；填写时附上 D10-new-005 与编号 S0602-8742。把上述事实落到联网任务 HardFault/竞态/栈溢出场景：日志样例：Backtrace: 0x42012345:0x3fc91234 0x4200abcd:0x3fc91260，最终以 `python3 tools/verdiff.py query --component esp-idf --from v5.1…` 输出复核（D10-new-005 / S0602-8742）。将条目含版本范围/来源/日期列为 D10-new-005 的必填证据（编号 S0602-8742）。

## 实践要点速览（8 条）（D10-new-005）

1. **范围与完成定义。** 「RTOS 网络崩溃项目版本差异知识库指南」的第一约束是边界：对象联网任务 HardFault/竞态/栈溢出，方法版本差异知识库，禁止把示例值当实测，任何范围外优化另立任务。记录 D10-new-005：对象联网任务 HardFault/竞态/栈溢出，方法版本差异知识库，验收命令 `python3 tools/verdiff.py query --component esp-idf --from v5.1…`。
2. **输入证据与上下文。** 把 ESP-IDF Fatal Errors 文档的适用版本、章节与本地 `python3 tools/verdiff.py query --component esp-idf --from v5.1…` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 rag-version-diff，来源锚点 ESP-IDF Fatal Errors 文档，算例/预算种子 602 示例：帧长 10 B、CRC16=0x2A3A、RSSI -92 dBm、退避 4 s、输入约 922 token/输出约 242 token（示例单价折算 USD 0.000567）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF Fatal Errors 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D10-new-005：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…；寄存器/字段 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `python3 tools/verdiff.py query --component esp-idf --from v5.1…` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D10-new-005：先执行 `python3 tools/verdiff.py query --component esp-idf --from v5.1…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D10-new-005）：条目含版本范围/来源/日期；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：把 latest 当固定版本；次级风险：遗漏破坏性变更。两者都应写成反例/失败注入并加入回归集。反例记录（D10-new-005）：把 latest 当固定版本；次级风险遗漏破坏性变更。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 602 示例：帧长 10 B、CRC16=0x2A3A、RSSI -92 dBm、退避 4 s、输入约 922 token/输出约 242 token（示例单价折算 USD 0.000567） 记录。边界记录（D10-new-005）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `python3 tools/verdiff.py query --component esp-idf --from v5.1…` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D10-new-005）：下次重跑 `python3 tools/verdiff.py query --component esp-idf --from v5.1…`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D10-new-005）

以下命令按联网任务 HardFault/竞态/栈溢出与版本差异知识库的路径改写后执行，输出与版本需保存到证据目录（记录 D10-new-005）。

```bash
python3 tools/verdiff.py query --component esp-idf --from v5.1 --to v5.3
grep -n 'IDF_VERSION' $IDF_PATH/components/esp_common/include/esp_idf_version.h
idf.py --version
idf.py monitor
espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf
# 证据保存与校验：种子 602 示例：帧长 10 B、CRC16=0x2A3A、RSSI -92 dBm、退避 4 s、输入约 922 token/输出约 242 token（示例单价折算 USD 0.000567）
sha256sum evidence_D10-new-005.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D10-new-005）

```json
{
  "topic": "rag-version-diff",
  "domain": "rtos-net-crash",
  "steps": [
    "收集 release notes 与迁移指南。",
    "结构化为（组件, from, to, 变更, 影响, 迁移）。"
  ],
  "checks": [
    "条目含版本范围/来源/日期",
    "查询按版本过滤",
    "迁移步骤可执行"
  ],
  "source": "ESP-IDF Fatal Errors 文档",
  "verified_at": "2026-12-16"
}
```

## 风险与证据矩阵（D10-new-005）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「RTOS 网络崩溃项目版本差异知识库指南」核对：HardFault 随机出现 | 空指针/野指针/栈溢出/中断优先级违规 | CFSR/HFSR + addr2line + coredump | PC/LR 定位到具体函数且修复后复现 0 次 |
| 检查维度 2 | 「RTOS 网络崩溃项目版本差异知识库指南」核对：任务卡死但 WDT 未触发 | 未订阅看门狗或喂狗点错误 | esp_task_wdt 状态 + 任务列表 | 阻塞任务超时触发 TWDT 并打印任务名 |
| 检查维度 3 | 「RTOS 网络崩溃项目版本差异知识库指南」核对：栈溢出 | 任务栈过小或大数组在栈上 | uxTaskGetStackHighWaterMark + 栈溢出 hook | 所有任务水线 ≥25% 栈大小 |
| 检查维度 4 | 「RTOS 网络崩溃项目版本差异知识库指南」核对：条目含版本范围/来源/日期 | 是否满足「条目含版本范围/来源/日期」 | 命令 `python3 tools/verdiff.py query --component… | 通过 / 需复核（D10-new-005） |
| 检查维度 5 | 「RTOS 网络崩溃项目版本差异知识库指南」核对：查询按版本过滤 | 是否满足「查询按版本过滤」 | 命令 `python3 tools/verdiff.py query --component… | 通过 / 需复核（D10-new-005） |

## 资源与成本口径（D10-new-005）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 922 token / 输出约 242 token | 按示例单价折算 USD 0.000567；种子 602 示例：帧长 10 B、CRC16=0x2A3A、RSSI -92 dBm、退避 4 s、输入约 922 token/输出约 242 token（示例单价折算 USD 0.000567） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -92 dBm，帧长 10 B，CRC16=0x2A3A | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D10-new-005 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D10-new-005）

- **误区 1：** 把「把 latest 当固定版本」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D10-new-005）。纠正：遗漏破坏性变更（记录 D10-new-005）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Fatal Errors 文档的适用版本/章节需与联网任务 HardFault/竞态/栈溢出匹配（D10-new-005）。纠正：版本号/分支名混淆（记录 D10-new-005）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖遗漏破坏性变更，必须保留失败输出与 diff（D10-new-005）。纠正：链接失效未更新（记录 D10-new-005）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 602 示例：帧长 10 B、CRC16=0x2A3A、RSSI -92 dBm、退避 4 s、输入约 922 token/输出约 242 token（示例单价折算 USD 0.000567） 仅作口径说明，上板需仪器与环境记录（D10-new-005）。纠正：网络回调中阻塞/递归导致栈溢出（记录 D10-new-005）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D10-new-005）。纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D10-new-005）。

## 验收核对表（D10-new-005）

- [ ] 条目含版本范围/来源/日期（D10-new-005）
- [ ] 查询按版本过滤（D10-new-005）
- [ ] 迁移步骤可执行（D10-new-005）
- [ ] 定期复查记录（D10-new-005）
- [ ] 24 h 压力测试 0 HardFault（D10-new-005）
- [ ] 所有任务水线 ≥25%（D10-new-005）
- [ ] 已保存 `python3 tools/verdiff.py query --component esp-idf --from v5.1…` 的原始输出、退出码与版本/日期（2026-12-16…（D10-new-005）
- [ ] 已核对 ESP-IDF Fatal Errors 文档的适用版本/章节并标注来源（D10-new-005）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D10-new-005）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D10-new-005）

## 关联阅读（D10-new-005）

- 配套深化页：[r05-deepen-005-rag-version-diff-mcp-perm.md](r05-deepen-005-rag-version-diff-mcp-perm.md)
- 同模块关联：[r05-002-rag-register-manual-index.md](r05-002-rag-register-manual-index.md)
- 跨模块阅读 D13：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)
- 跨模块入口（D15）：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)

## 来源与口径核对（D10-new-005）

以下来源用于「RTOS 网络崩溃项目版本差异知识库指南」 口径核对（记录 D10-new-005），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Fatal Errors 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-005）
- ESP-IDF Core Dump 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-005）
- ESP-IDF FreeRTOS 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-005）
- ESP-IDF 看门狗文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-005）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-005）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-005）

---

**上一篇**：[专题：错误码知识库（以太网 PHY）](./r05-004-rag-error-code-kb.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[引用落地与拒绝机制：BLE GATT 实战](./r05-006-rag-citation-grounding.md)
