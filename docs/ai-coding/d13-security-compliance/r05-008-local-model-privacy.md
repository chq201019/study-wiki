---
title: "本地模型隐私与隔离——面向RTOS 网络崩溃的操作与验收"
description: "本地推理服务的数据隔离、缓存清理与访问控制；结合联网任务 HardFault/竞态/栈溢出（ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…（核验日期 2026-12-16）。"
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

# 本地模型隐私与隔离——面向RTOS 网络崩溃的操作与验收

「本地模型隐私与隔离——面向RTOS 网络崩溃的操作与验收」不假设读者已记住手册细节，因此把对象「联网任务 HardFault/竞态/栈溢出」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D13-new-008）。本页按本地模型隐私与隔离组织：验收命令为 `ss -tlnp | grep -E '11434|8000'`，通过标准为「仅监听本机/内网」，核验日期 2026-12-16；算例口径种子 3920 示例：帧长 88 B、CRC16=0x6650、RSSI -55 dBm、退避 1 s、输入约 1440 token/输出约 200 token（示例单价折算 USD 0.000672）。

## 事实速查与参数表：本地模型隐私与隔离——面向RTOS…（D13-new-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 联网任务 HardFault/竞态/栈溢出 · 记录 D13-new-008 |
| 主题焦点 | 本地推理服务的数据隔离、缓存清理与访问控制；结合联网任务 HardFault/竞态/栈溢出（ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F,… · 记录 D13-new-008 |
| 关键参数/锚点 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… · 记录 D13-new-008 |
| 寄存器/环境/约束 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… · 记录 D13-new-008 |
| 主验证命令 | `ss -tlnp \| grep -E '11434\|8000'` · 记录 D13-new-008 |
| 验收指标 | 仅监听本机/内网 · 记录 D13-new-008 |
| 适用版本/核验日期 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…；核验日期：2026-12-16 · 记录 D13-new-008 |

## 关键字段与命令速查表：本地模型隐私与隔离——面向RTOS…（D13-new-008）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840 (Cortex-M4F, Zephyr)… | 页面对象 RTOS 网络崩溃（D13-new-008） |
| 关键参数与范围 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SWD J-Link/ST-Link、UART 日志、RTT、晶振、复位脚、电源纹波、看门狗喂狗点 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py monitor ; espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf ; xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled. ; Core 0 register dump: PC : 0x42012345 PS : 0x00060033 ; Backtrace:… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3920 示例：帧长 88 B、CRC16=0x6650、RSSI -55 dBm、退避 1 s、输入约 1440 token/输出约 200 token（示例单价折算 USD 0.000672） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-fatal；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D13-new-008 的版本、链接与复查周期 |

## 事实与参数记录（D13-new-008）

- **事实 1：** 本地模型服务只监听内网/本机 socket，禁止暴露公网端口。（D13-new-008）
- **事实 2：** 请求日志与临时缓存可能含敏感内容，设置不落盘或定期清理。（D13-new-008）
- **事实 3：** 多用户环境隔离进程/模型实例目录与端口，避免缓存串扰。（D13-new-008）
- **事实 4：** 模型文件来源与哈希固定，禁止运行未验证的社区权重。（D13-new-008）
- **事实 5：** Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D13-new-008）
- **事实 6：** Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D13-new-008）
- **事实 7：** CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D13-new-008）
- **事实 8：** FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark 返回历史最小剩余栈（单位 StackType_t）。（D13-new-008）
- **事实 9：** 本地推理服务的数据隔离、缓存清理与访问控制：本页采用联网任务 HardFault/竞态/栈溢出作为落地对象，示例值均标注条件（D13-new-008）
- **事实 10：** 种子 3920 示例：帧长 88 B、CRC16=0x6650、RSSI -55 dBm、退避 1 s、输入约 1440 token/输出约 200 token（示例单价折算 USD 0.000672）（D13-new-008）

## 场景拆解与适用边界：本地模型隐私与隔离——面向RTOS…（D13-new-008）

页面 D13-new-008 面向需要交付结果的读者：核心是联网任务 HardFault/竞态/栈溢出的本地模型隐私与隔离，参数按任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… 核对，种子 3920 示例：帧长 88 B、CRC16=0x6650、RSSI -55 dBm、退避 1 s、输入约 1440 token/输出约 200 token（示例单价折算 USD 0.000672）。（记录 S3920-7997/1） 团队复用时把本页的检查清单和模板放入联网任务 HardFault/竞态/栈溢出的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S3920-7997/2）

具体到 D13-new-008：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程。检查 D13-new-008 时不要漏掉：panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs；把它对应到编号 S3920-7997 的命令输出。将典型故障现象：HardFault 随机出现（网络负载高时） 列为 D13-new-008 的必填证据（编号 S3920-7997）。

面向联网任务 HardFault/竞态/栈溢出，典型故障现象：任务卡死但看门狗未触发；若偏差超阈值，按 D13-new-008 的步骤回退（S3920-7997）。结合联网任务 HardFault/竞态/栈溢出的现场条件，日志样例：Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled.；在 D13-new-008 中以 `ss -tlnp | grep -E '11434|8000'` 复验并登记 S3920-7997。编号 S3920-7997（D13-new-008）的算例条件：CRC16=0x6650，帧长 88 B，信号 -55 dBm，重试退避 1 s，预算 1440+200 token（USD 0.000672）。

如果 ESP-IDF Fatal Errors 文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「本地模型隐私与隔离——面向RTOS 网络崩溃的操作与验收」）。（记录 S3920-7997/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S3920-7997/4）

对 D13-new-008 的验收而言，日志样例：Backtrace: 0x42012345:0x3fc91234 0x4200abcd:0x3fc91260；核对通过后登记 S3920-7997。从风险控制角度，请求日志记录完整 prompt；在 D13-new-008 中把它写成失败注入或回归用例（S3920-7997）。对 D13-new-008 的验收而言，本地模型服务只监听内网/本机 socket，禁止暴露公网端口。（D13-new-008）；核对通过后登记 S3920-7997（补充：见「本地模型隐私与隔离——面向RTOS 网络崩溃的操作与验收」）。记录 D13-new-008/S3920-7997 的示例参数：88 B 帧、0x6650 校验、-55 dBm、1 s 退避、1440/200 token（USD 0.000672）。

围绕「本地模型隐私与隔离——面向RTOS 网络崩溃的操作与验收」（记录 D13-new-008），工程对象是联网任务 HardFault/竞态/栈溢出，本轮用本地模型隐私与隔离把现象、证据与验收拆成可复跑步骤，种子 3920 示例：帧长 88 B、CRC16=0x6650、RSSI -55 dBm、退避 1 s、输入约 1440 token/输出约 200 token（示例单价折算 USD 0.000672）。（记录 S3920-7997/5） 对 D13-new-008 的预算口径（S3920-7997）：输入 1440 token、输出 200 token、折算 USD 0.000672；伴随 0x6650/88 B/-55 dBm/1 s 的复算参数。本页 D13-new-008 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S3920-7997/6）

对 D13-new-008 的验收而言，多用户环境隔离进程/模型实例目录与端口，避免缓存串扰。（D13-new-008）；核对通过后登记 S3920-7997（补充：见「本地模型隐私与隔离——面向RTOS 网络崩溃的操作与验收」）。在执行记录中补充：Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D13-new-008），并由 D13-new-008 的验收清单核对（S3920-7997）。把以下内容写入 D13-new-008 的复现记录：CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D13-new-008）（S3920-7997）。

## 核心操作要点（8 条）（D13-new-008）

1. **范围与完成定义。** 处理「本地模型隐私与隔离——面向RTOS 网络崩溃的操作与验收」时先固定完成定义：以 `ss -tlnp | grep -E '11434|8000'` 复跑并满足「仅监听本机/内网」，改动范围限定在联网任务 HardFault/竞态/栈溢出，不顺手修改无关模块。记录 D13-new-008：对象联网任务 HardFault/竞态/栈溢出，方法本地模型隐私与隔离，验收命令 `ss -tlnp | grep -E '11434|8000'`。
2. **输入证据与上下文。** 把 ESP-IDF Fatal Errors 文档的适用版本、章节与本地 `ss -tlnp | grep -E '11434|8000'` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 local-model-privacy，来源锚点 ESP-IDF Fatal Errors 文档，算例/预算种子 3920 示例：帧长 88 B、CRC16=0x6650、RSSI -55 dBm、退避 1 s、输入约 1440 token/输出约 200 token（示例单价折算 USD 0.000672）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 3920 示例：帧长 88 B、CRC16=0x6650、RSSI -55 dBm、退避 1 s、输入约 1440 token/输出约 200 token（示例单价折算 USD 0.000672） 仅用于说明计算口径。核验口径 D13-new-008：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…；寄存器/字段 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D13-new-008：先执行 `ss -tlnp | grep -E '11434|8000'` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖仅监听本机/内网与异常路径；保留 `ss -tlnp | grep -E '11434|8000'` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D13-new-008）：仅监听本机/内网；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D13-new-008）：服务绑定 0.0.0.0 暴露公网；次级风险请求日志记录完整 prompt。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D13-new-008）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D13-new-008）：下次重跑 `ss -tlnp | grep -E '11434|8000'`，更新来源日期与遗留项清单。

## 可执行示例与模板（D13-new-008）

以下命令按联网任务 HardFault/竞态/栈溢出与本地模型隐私与隔离的路径改写后执行，输出与版本需保存到证据目录（记录 D13-new-008）。

```bash
ss -tlnp | grep -E '11434|8000'
iptables -L -n -v | head -20
ls -l ~/.ollama/models 2>/dev/null | head
idf.py monitor
espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf
# 证据保存与校验：种子 3920 示例：帧长 88 B、CRC16=0x6650、RSSI -55 dBm、退避 1 s、输入约 1440 token/输出约 200 token（示例单价折算 USD 0.000672）
sha256sum evidence_D13-new-008.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D13-new-008）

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

## 判定矩阵与证据（D13-new-008）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「本地模型隐私与隔离——面向RTOS…」核对：HardFault 随机出现 | 空指针/野指针/栈溢出/中断优先级违规 | CFSR/HFSR + addr2line + coredump | PC/LR 定位到具体函数且修复后复现 0 次 |
| 检查维度 2 | 「本地模型隐私与隔离——面向RTOS…」核对：任务卡死但 WDT 未触发 | 未订阅看门狗或喂狗点错误 | esp_task_wdt 状态 + 任务列表 | 阻塞任务超时触发 TWDT 并打印任务名 |
| 检查维度 3 | 「本地模型隐私与隔离——面向RTOS…」核对：栈溢出 | 任务栈过小或大数组在栈上 | uxTaskGetStackHighWaterMark + 栈溢出 hook | 所有任务水线 ≥25% 栈大小 |
| 检查维度 4 | 「本地模型隐私与隔离——面向RTOS…」核对：仅监听本机/内网 | 是否满足「仅监听本机/内网」 | 命令 `ss -tlnp \| grep -E '11434\|8000'` 输出/日志 | 通过 / 需复核（D13-new-008） |
| 检查维度 5 | 「本地模型隐私与隔离——面向RTOS…」核对：日志不落敏感内容 | 是否满足「日志不落敏感内容」 | 命令 `ss -tlnp \| grep -E '11434\|8000'` 输出/日志 | 通过 / 需复核（D13-new-008） |

## 资源与成本口径（D13-new-008）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1440 token / 输出约 200 token | 按示例单价折算 USD 0.000672；种子 3920 示例：帧长 88 B、CRC16=0x6650、RSSI -55 dBm、退避 1 s、输入约 1440 token/输出约 200 token（示例单价折算 USD 0.000672） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -55 dBm，帧长 88 B，CRC16=0x6650 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D13-new-008 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D13-new-008）

- **误区 1：** 把「服务绑定 0.0.0.0 暴露公网」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D13-new-008）。纠正：请求日志记录完整 prompt（记录 D13-new-008）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Fatal Errors 文档的适用版本/章节需与联网任务 HardFault/竞态/栈溢出匹配（D13-new-008）。纠正：多用户共用目录（记录 D13-new-008）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖请求日志记录完整 prompt，必须保留失败输出与 diff（D13-new-008）。纠正：权重来源不明（记录 D13-new-008）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3920 示例：帧长 88 B、CRC16=0x6650、RSSI -55 dBm、退避 1 s、输入约 1440 token/输出约 200 token（示例单价折算 USD 0.000672） 仅作口径说明，上板需仪器与环境记录（D13-new-008）。纠正：网络回调中阻塞/递归导致栈溢出（记录 D13-new-008）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D13-new-008）。纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D13-new-008）。

## 交付前自查（D13-new-008）

- [ ] 仅监听本机/内网（D13-new-008）
- [ ] 日志不落敏感内容（D13-new-008）
- [ ] 租户隔离验证（D13-new-008）
- [ ] 模型哈希登记（D13-new-008）
- [ ] 24 h 压力测试 0 HardFault（D13-new-008）
- [ ] 所有任务水线 ≥25%（D13-new-008）
- [ ] 已保存 `ss -tlnp | grep -E '11434|8000'` 的原始输出、退出码与版本/日期（2026-12-16）（D13-new-008）
- [ ] 已核对 ESP-IDF Fatal Errors 文档的适用版本/章节并标注来源（D13-new-008）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D13-new-008）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D13-new-008）

## 相关条目（D13-new-008）

- 配套深化页：[r05-deepen-008-local-model-privacy-failure-postmortem.md](r05-deepen-008-local-model-privacy-failure-postmortem.md)
- 同模块关联：[r05-010-ota-signing-key.md](r05-010-ota-signing-key.md)
- 跨模块阅读 D16：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D15）：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)
- 跨模块入口（D18）：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)

## 来源与访问日期（D13-new-008）

以下来源用于「本地模型隐私与隔离——面向RTOS 网络崩溃的操作与验收」 口径核对（记录 D13-new-008），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Fatal Errors 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-008）
- ESP-IDF Core Dump 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-008）
- ESP-IDF FreeRTOS 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-008）
- ESP-IDF 看门狗文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-008）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-008）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-008）

---

**上一篇**：[以太网 PHY/RJ45 链路与 RMII场景下的日志留存与清理策略](./r05-007-log-retention-policy.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：云模型数据条款与 DPA（BLE GATT）](./r05-009-cloud-dpa-terms.md)
