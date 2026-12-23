---
title: "深化：本地模型隐私与隔离——面向RTOS 网络崩溃的操作与验收——失败案例复盘"
description: "失败案例复盘：围绕「本地模型隐私与隔离——面向RTOS 网络崩溃的操作与验收」补充联网任务 HardFault/竞态/栈溢出场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d13", "安全、隐私与合规许可", "rtos-net-crash", "topic/rtos"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d13-security-compliance/r05-008-local-model-privacy.md"
sources:
  - "ESP-IDF Fatal Errors 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Core Dump 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF FreeRTOS 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 看门狗文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "lwIP 2.1.x 官方文档 · https://www.nongnu.org/lwip/2_1_x/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 本地模型隐私与隔离——面向RTOS 网络崩溃的操作与验收——失败案例复盘

「深化：本地模型隐私与隔离——面向RTOS 网络崩溃的操作与验收——失败案例复盘」不假设读者已记住手册细节，因此把对象「联网任务 HardFault/竞态/栈溢出」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D13-deepen-008）。本页按失败案例复盘组织：验收命令为 `ss -tlnp | grep -E '11434|8000'`，通过标准为「仅监听本机/内网」，核验日期 2026-12-16；算例口径种子 3933 示例：帧长 101 B、CRC16=0x944D、RSSI -68 dBm、退避 8 s、输入约 1453 token/输出约 213 token（示例单价折算 USD 0.000692）。

## 本页信息卡：深化：本地模型隐私与隔离——面向RTOS…（D13-deepen-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 联网任务 HardFault/竞态/栈溢出 · 记录 D13-deepen-008 |
| 主题焦点 | 失败案例复盘：围绕「本地模型隐私与隔离——面向RTOS 网络崩溃的操作与验收」补充联网任务 HardFault/竞态/栈溢出场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D13-deepen-008 |
| 关键参数/锚点 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… · 记录 D13-deepen-008 |
| 寄存器/环境/约束 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… · 记录 D13-deepen-008 |
| 主验证命令 | `ss -tlnp \| grep -E '11434\|8000'` · 记录 D13-deepen-008 |
| 验收指标 | 仅监听本机/内网 · 记录 D13-deepen-008 |
| 适用版本/核验日期 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…；核验日期：2026-12-16 · 记录 D13-deepen-008 |

## 协议字段与现象速查：深化：本地模型隐私与隔离——面向RTOS…（D13-deepen-008）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840 (Cortex-M4F, Zephyr)… | 页面对象 RTOS 网络崩溃（D13-deepen-008） |
| 关键参数与范围 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SWD J-Link/ST-Link、UART 日志、RTT、晶振、复位脚、电源纹波、看门狗喂狗点 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py monitor ; espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf ; xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled. ; Core 0 register dump: PC : 0x42012345 PS : 0x00060033 ; Backtrace:… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3933 示例：帧长 101 B、CRC16=0x944D、RSSI -68 dBm、退避 8 s、输入约 1453 token/输出约 213 token（示例单价折算 USD 0.000692） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-fatal；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D13-deepen-008 的版本、链接与复查周期 |

## 10 条具体事实（D13-deepen-008）

- **事实 1：** 本地模型服务只监听内网/本机 socket，禁止暴露公网端口。（D13-deepen-008）
- **事实 2：** 请求日志与临时缓存可能含敏感内容，设置不落盘或定期清理。（D13-deepen-008）
- **事实 3：** 多用户环境隔离进程/模型实例目录与端口，避免缓存串扰。（D13-deepen-008）
- **事实 4：** 模型文件来源与哈希固定，禁止运行未验证的社区权重。（D13-deepen-008）
- **事实 5：** Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D13-deepen-008）
- **事实 6：** Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D13-deepen-008）
- **事实 7：** CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D13-deepen-008）
- **事实 8：** FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark 返回历史最小剩余栈（单位 StackType_t）。（D13-deepen-008）
- **事实 9：** 本地推理服务的数据隔离、缓存清理与访问控制：本页采用联网任务 HardFault/竞态/栈溢出作为落地对象，示例值均标注条件（D13-deepen-008）
- **事实 10：** 种子 3933 示例：帧长 101 B、CRC16=0x944D、RSSI -68 dBm、退避 8 s、输入约 1453 token/输出约 213 token（示例单价折算 USD 0.000692）（D13-deepen-008）

## 对象拆解与边界：深化：本地模型隐私与隔离——面向RTOS…（D13-deepen-008）

页面 D13-deepen-008 以联网任务 HardFault/竞态/栈溢出为中心，不做范围外改动；主线失败案例复盘，种子 3933 示例：帧长 101 B、CRC16=0x944D、RSSI -68 dBm、退避 8 s、输入约 1453 token/输出约 213 token（示例单价折算 USD 0.000692）。（记录 S3933-2070/1） 事实依据来自 ESP-IDF Fatal Errors 文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…。（记录 S3933-2070/2）

在 D13-deepen-008 的证据表中补一行：本地模型服务只监听内网/本机 socket，禁止暴露公网端口。（D13-deepen-008）（编号 S3933-2070）。将多用户环境隔离进程/模型实例目录与端口，避免缓存串扰。（D13-deepen-008） 列为 D13-deepen-008 的必填证据（编号 S3933-2070）。对 D13-deepen-008 而言，Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D13-deepen-008），这是后续判定与回归的依据（S3933-2070）。

面向联网任务 HardFault/竞态/栈溢出，Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D13-deepen-008）；若偏差超阈值，按 D13-deepen-008 的步骤回退（S3933-2070）。结合失败案例复盘，FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark 返回历史最小剩余栈（单位 StackType_t）。（D13-deepen-008）；若与预期不符，按 S3933-2070 回到原始证据定位（D13-deepen-008）。本页 S3933-2070 复算样例：0x944D（CRC16）、101 B 载荷、-68 dBm、8 s、1453/213 token、USD 0.000692，记录于 D13-deepen-008。

如果 ESP-IDF Fatal Errors 文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「深化：本地模型隐私与隔离——面向RTOS 网络崩溃的操作与验收——失败案例复盘」）。（记录 S3933-2070/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S3933-2070/4）

把以下内容写入 D13-deepen-008 的复现记录：种子 3933 示例：帧长 101 B、CRC16=0x944D、RSSI -68 dBm、退避 8 s、输入约 1453 token/输出约 213 token（示例单价折算 USD 0.000692）（D13-deepen-008）（S3933-2070）。从风险控制角度，Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED；ESP32 异常打印 PC/EXCVADDR/Backtrace；在 D13-deepen-008 中把它写成失败注入或回归用例（S3933-2070）。在 D13-deepen-008 的核查（编号 S3933-2070）中，J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计。记录 D13-deepen-008/S3933-2070 的示例参数：101 B 帧、0x944D 校验、-68 dBm、8 s 退避、1453/213 token（USD 0.000692）。

D13-deepen-008 把「深化：本地模型隐私与隔离——面向RTOS 网络崩溃的操作与验收——失败案例复盘」当作可验证工程：对象联网任务 HardFault/竞态/栈溢出，方法失败案例复盘，预算口径种子 3933 示例：帧长 101 B、CRC16=0x944D、RSSI -68 dBm、退避 8 s、输入约 1453 token/输出约 213 token（示例单价折算 USD 0.000692）。（记录 S3933-2070/5） 示例值核对行（D13-deepen-008 / S3933-2070）：101 B、CRC16=0x944D、-68 dBm、退避 8 s、token 1453/213、费用 USD 0.000692。验收以「仅监听本机/内网」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S3933-2070/6）

工作底稿里应保留这一条：典型故障现象：任务卡死但看门狗未触发（D13-deepen-008 / S3933-2070）。面向联网任务 HardFault/竞态/栈溢出的交叉验证：日志样例：Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled.，与 S3933-2070 对应的日志/抓包时间窗一并归档（D13-deepen-008）。本页证据要求写明：日志样例：Backtrace: 0x42012345:0x3fc91234 0x4200abcd:0x3fc91260，并据此记录 S3933-2070。

## 交付要点（8 条）（D13-deepen-008）

1. **范围与完成定义。** 「深化：本地模型隐私与隔离——面向RTOS 网络崩溃的操作与验收——失败案例复盘」的第一约束是边界：对象联网任务 HardFault/竞态/栈溢出，方法失败案例复盘，禁止把示例值当实测，任何范围外优化另立任务。记录 D13-deepen-008：对象联网任务 HardFault/竞态/栈溢出，方法失败案例复盘，验收命令 `ss -tlnp | grep -E '11434|8000'`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 local-model-privacy-failure-postmortem，来源锚点 ESP-IDF Fatal Errors 文档，算例/预算种子 3933 示例：帧长 101 B、CRC16=0x944D、RSSI -68 dBm、退避 8 s、输入约 1453 token/输出约 213 token（示例单价折算 USD 0.000692）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF Fatal Errors 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D13-deepen-008：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…；寄存器/字段 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D13-deepen-008：先执行 `ss -tlnp | grep -E '11434|8000'` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖仅监听本机/内网与异常路径；保留 `ss -tlnp | grep -E '11434|8000'` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D13-deepen-008）：仅监听本机/内网；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D13-deepen-008）：服务绑定 0.0.0.0 暴露公网；次级风险请求日志记录完整 prompt。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D13-deepen-008）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D13-deepen-008）：下次重跑 `ss -tlnp | grep -E '11434|8000'`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D13-deepen-008）

以下命令按联网任务 HardFault/竞态/栈溢出与失败案例复盘的路径改写后执行，输出与版本需保存到证据目录（记录 D13-deepen-008）（补充：见「深化：本地模型隐私与隔离——面向RTOS 网络崩溃的操作与验收——失败案例复盘」）。

```bash
ss -tlnp | grep -E '11434|8000'
iptables -L -n -v | head -20
ls -l ~/.ollama/models 2>/dev/null | head
idf.py monitor
espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf
# 证据保存与校验：种子 3933 示例：帧长 101 B、CRC16=0x944D、RSSI -68 dBm、退避 8 s、输入约 1453 token/输出约 213 token（示例单价折算 USD 0.000692）
sha256sum evidence_D13-deepen-008.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D13-deepen-008）

```json
{
  "topic": "local-model-privacy",
  "domain": "rtos-net-crash",
  "steps": [
    "配置监听地址与防火墙。",
    "关闭/脱敏请求日志，清理临时文件。"
  ],
  "checks": [
    "仅监听本机/内网",
    "日志不落敏感内容",
    "租户隔离验证"
  ],
  "source": "ESP-IDF Fatal Errors 文档",
  "verified_at": "2026-12-16"
}
```

## 证据与判定表（D13-deepen-008）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：本地模型隐私与隔离——面向RTOS…」核对：HardFault 随机出现 | 空指针/野指针/栈溢出/中断优先级违规 | CFSR/HFSR + addr2line + coredump | PC/LR 定位到具体函数且修复后复现 0 次 |
| 检查维度 2 | 「深化：本地模型隐私与隔离——面向RTOS…」核对：任务卡死但 WDT 未触发 | 未订阅看门狗或喂狗点错误 | esp_task_wdt 状态 + 任务列表 | 阻塞任务超时触发 TWDT 并打印任务名 |
| 检查维度 3 | 「深化：本地模型隐私与隔离——面向RTOS…」核对：栈溢出 | 任务栈过小或大数组在栈上 | uxTaskGetStackHighWaterMark + 栈溢出 hook | 所有任务水线 ≥25% 栈大小 |
| 检查维度 4 | 「深化：本地模型隐私与隔离——面向RTOS…」核对：仅监听本机/内网 | 是否满足「仅监听本机/内网」 | 命令 `ss -tlnp \| grep -E '11434\|8000'` 输出/日志 | 通过 / 需复核（D13-deepen-008） |
| 检查维度 5 | 「深化：本地模型隐私与隔离——面向RTOS…」核对：日志不落敏感内容 | 是否满足「日志不落敏感内容」 | 命令 `ss -tlnp \| grep -E '11434\|8000'` 输出/日志 | 通过 / 需复核（D13-deepen-008） |

## 时间窗口与预算（D13-deepen-008）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1453 token / 输出约 213 token | 按示例单价折算 USD 0.000692；种子 3933 示例：帧长 101 B、CRC16=0x944D、RSSI -68 dBm、退避 8 s、输入约 1453 token/输出约 213 token（示例单价折算 USD 0.000692） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -68 dBm，帧长 101 B，CRC16=0x944D | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D13-deepen-008 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D13-deepen-008）

- **误区 1：** 把「服务绑定 0.0.0.0 暴露公网」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D13-deepen-008）。纠正：请求日志记录完整 prompt（记录 D13-deepen-008）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Fatal Errors 文档的适用版本/章节需与联网任务 HardFault/竞态/栈溢出匹配（D13-deepen-008）。纠正：多用户共用目录（记录 D13-deepen-008）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖请求日志记录完整 prompt，必须保留失败输出与 diff（D13-deepen-008）。纠正：权重来源不明（记录 D13-deepen-008）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3933 示例：帧长 101 B、CRC16=0x944D、RSSI -68 dBm、退避 8 s、输入约 1453 token/输出约 213 token（示例单价折算 USD 0.000692） 仅作口径说明，上板需仪器与环境记录（D13-deepen-008）。纠正：网络回调中阻塞/递归导致栈溢出（记录 D13-deepen-008）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D13-deepen-008）。纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D13-deepen-008）。

## 核对清单（D13-deepen-008）

- [ ] 仅监听本机/内网（D13-deepen-008）
- [ ] 日志不落敏感内容（D13-deepen-008）
- [ ] 租户隔离验证（D13-deepen-008）
- [ ] 模型哈希登记（D13-deepen-008）
- [ ] 24 h 压力测试 0 HardFault（D13-deepen-008）
- [ ] 所有任务水线 ≥25%（D13-deepen-008）
- [ ] 已保存 `ss -tlnp | grep -E '11434|8000'` 的原始输出、退出码与版本/日期（2026-12-16）（D13-deepen-008）
- [ ] 已核对 ESP-IDF Fatal Errors 文档的适用版本/章节并标注来源（D13-deepen-008）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D13-deepen-008）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D13-deepen-008）

## 关联页面（D13-deepen-008）

- 基础页：[r05-008-local-model-privacy.md](r05-008-local-model-privacy.md)
- 同模块关联：[r05-deepen-009-cloud-dpa-terms-weaknet-stress.md](r05-deepen-009-cloud-dpa-terms-weaknet-stress.md)
- 跨模块阅读 D16：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D15）：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)
- 跨模块入口（D18）：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)

## 引用来源与核验（D13-deepen-008）

以下来源用于「深化：本地模型隐私与隔离——面向RTOS…」 口径核对（记录 D13-deepen-008），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Fatal Errors 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-008）
- ESP-IDF Core Dump 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-008）
- ESP-IDF FreeRTOS 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-008）
- ESP-IDF 看门狗文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-008）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-008）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-008）

---

**上一篇**：[以太网 PHY/RJ45 链路与 RMII场景下的日志留存与清理策略——跨工具同任务对照](./r05-deepen-007-log-retention-policy-cross-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：云模型数据条款与 DPA（BLE GATT）——弱网与并发压测](./r05-deepen-009-cloud-dpa-terms-weaknet-stress.md)
