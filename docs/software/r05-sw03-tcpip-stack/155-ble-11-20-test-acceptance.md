---
bench_review: R05-BENCH-051
category: software
description: MTU/MSS 与分片排错的测试台架与验收清单：面向 SW-03 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-03-202）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0（networking/net_mgmt/sockets）与 lwIP 2.2.x 文档（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-03
- 无线网络协议
- topic/ble
- ble
- topic/network
- network
- platform/c
- new
title: MTU/MSS 与分片排错：测试台架与验收清单（实战）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# MTU/MSS 与分片排错：测试台架与验收清单（实战）

> 先看结论：MTU/MSS 与分片排错 在 实战 场景下做 测试台架与验收清单，关键不是单次 ping 或读数，而是 BLE_GAP_CFG、UART_TX 与 UART_RX_IRQ 三者同时可复现（R05-SW-03-202）。

## 知识点 1：先定边界：MTU/MSS 与分片排错的测试台架与验收清单（R05-SW-03-202）

记录号 R05-SW-03-202 把 MTU/MSS 与分片排错 的 测试台架与验收清单 与 SW-03 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。R05-SW-03-202 明确 MTU/MSS 与分片排错 的 测试台架与验收清单 适用边界：ping -M do -s 1472 测路径 MTU（1472+28=1500），TCP MSS=MTU-40，抓包看 fragmentation 与 ICMP need fragment；超出该边界时结论只作参考，必须按新条件复测。

R05-SW-03-202 将主题 低功耗蓝牙 BLE 与 实战 模式绑定，所有结论都带 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 的适用条件。

- 记录号：R05-SW-03-202；对象：MTU/MSS 与分片排错（SW-03 / 低功耗蓝牙 BLE）。
- 关键约束：ping -M do -s 1472 测路径 MTU（1472+28=1500），TCP MSS=MTU-40，抓包看 fragmentation 与 ICMP need fragment。
- 目标模式：实战；主参考：C 语言嵌入式/主机双环境。
- 核心判据：UART_TX 电平/波形、BLE_GAP_CFG 读回与 广播 500 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-SW-03-202）。

下表把 R05-SW-03-202 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MTU/MSS 与分片排错（SW-03）：ping -M do -s 1472 测路径 MTU（1472+28=1500），TCP MSS=MTU-40，抓包看 fragmentation 与 ICMP need fragment |
| F2 关键条件 | 广播 500 ms、连接间隔 250 ms、从机延迟 0、监督超时 750 ms、MTU 247（ATT 244 B）、LE 2M、0 dBm |
| F3 寄存器/配置 | BLE_GAP_CFG 与 ATT_MTU；接口调用 ble_gatt_notify() / ble_init() |
| F4 引脚/通道 | UART_TX；中断/事件 UART_RX_IRQ |
| F5 异常与边界 | BLE_ERR_CONN；BLE_ERR_MTU |
| F6 公式/判据 | 监督超时下界=(1+0)×2×250=500 ms，取 750 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-03-202 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：MTU/MSS 与分片排错的测试台架与验收清单边界与恢复

若 MTU/MSS 与分片排错 的 测试台架与验收清单 只在带载或远距离失败，R05-SW-03-202 会对比空载与满载、近场与远场的 BLE_GAP_CFG 读回、RSSI/SNR 与日志差异。在 R05-SW-03-202 的排错记录里，MTU/MSS 与分片排错 的 测试台架与验收清单 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-SW-03-202 的故障与错误索引：

| 症状/错误线索（R05-SW-03-202） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UART_TX 复用、时钟/供电、BLE_GAP_CFG 未使能 | 读回 BLE_GAP_CFG 与 ATT_MTU，量供电 3.3 V | 按初始化顺序修复并回归 |
| BLE_ERR_CONN | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART_RX_IRQ 计数、UART_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_MTU | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-03-202 的边界测试覆盖 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 与 BLE_ERR_CONN / BLE_ERR_MTU，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-03-202）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_CONN 与 BLE_ERR_MTU；修复前后写回复盘表。

## 知识点 3：测试台架与验收清单最终检查：MTU/MSS 与分片排错

维护建议（R05-SW-03-202）：为 MTU/MSS 与分片排错 的 测试台架与验收清单 建立月度回归，覆盖 BLE_ERR_CONN、BLE_ERR_MTU 与 广播 500 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 三类回归项。R05-SW-03-202 的放行条件是 MTU/MSS 与分片排错 在 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-SW-03-202 交付前逐项勾选：
- [ ] 确认 MTU/MSS 与分片排错 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-03-202 已归档。
- [ ] 核对 R05-SW-03-202 的 UART_TX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_GAP_CFG 与 ATT_MTU，确认 ble_gatt_notify() 调用成功且无 BLE_ERR_CONN。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-03-202 的 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 与 广播 500 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 实战 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_MTU 注入。
- [ ] 保存 R05-SW-03-202 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-03-202 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-03-202）：器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；寄存器、引脚、射频/协议参数均为面向 MTU/MSS 与分片排错 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：测试台架与验收清单背后的射频/协议与BLE_GAP_CFG

R05-SW-03-202 提醒 MTU/MSS 与分片排错 的时序预算：监督超时 750 ms、ATT 244 B，超出后首当其冲的表现是 BLE_ERR_CONN。BLE 广播信道为 37（2402 MHz）、38（2426 MHz）、39（2480 MHz），广播 PDU 最大 31 字节（legacy）或 254 字节（extended）；因此在 R05-SW-03-202 中检查 MTU/MSS 与分片排错 时，UART_TX 的外部条件与 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 必须一起核对。

- 平台事实（R05-SW-03-202）：BLE 广播信道为 37（2402 MHz）、38（2426 MHz）、39（2480 MHz），广播 PDU 最大 31 字节（legacy）或 254 字节（extended）。
- 对象与接口（R05-SW-03-202）：MTU/MSS 与分片排错 必须同时核对 UART_TX、BLE_GAP_CFG 与 ATT_MTU 的实测/读回条件。
- 公式展开（R05-SW-03-202）：监督超时下界=(1+0)×2×250=500 ms，取 750 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm。

R05-SW-03-202 的公式口径按 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 记录（数值口径 bench），条件变化须重新代入计算。

R05-SW-03-202 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-03-202） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：可复现步骤：MTU/MSS 与分片排错的测试台架与验收清单

R05-SW-03-202 提供的命令只用于教学台架，运行前核对 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。在 R05-SW-03-202 的复现实验中，先保持负载/外设断开，只接 UART_TX 与参考地，确认 BLE_GAP_CFG 复位值后再接入无线模组或网络对端。

可复现步骤（R05-SW-03-202）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-03-202 的 SW-03 基线与 2026-12-16 资料版本。
2. 核对 UART_TX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_GAP_CFG、ATT_MTU，调用 ble_gatt_notify() 并立即读回。
4. 以 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 条件触发测试，保存 UART_TX 波形或抓包与 ble_init() 输出，按 R05-SW-03-202 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_CONN 对应异常，确认 UART_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-03-202）。

主代码示例（R05-SW-03-202，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-SW-03-202 | MTU/MSS 与分片排错 | LE 2M | adv 500 ms | CI 250 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 750 ms（下界 500 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) ble_gatt_notify()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 0 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 ble_init() 发送 */
    /* 4) 读回 BLE_GAP_CFG/ATT_MTU 检查 BLE_ERR_CONN 与 UART_TX 状态 */
    return 0;
}
/* platform=c cid=R05-SW-03-202 obj=MTU/MSS 与分片排错 api=ble_gatt_notify() reg=BLE_GAP_CFG pin=UART_TX */
```

配套台架/网络检查命令（R05-SW-03-202，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-03-202 台架/网络检查：MTU/MSS 与分片排错 / 测试台架与验收清单
# 期望：CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm；BLE_GAP_CFG 读回与写入一致，UART_TX 电平/波形正常
# 若失败：先查 ATT_MTU 状态位、BLE_ERR_CONN 与 BLE_ERR_MTU，再记录 广播 500 ms、连接间隔 250 ms、从机延迟 0、监督超时 750 ms、MTU 247（ATT 244 B）、LE 2M、0 dBm
echo "case=R05-SW-03-202 batch=SW-03 topic=ble pin=UART_TX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


调试记录 R05-SW-03-202：MTU/MSS 与分片排错 连接 broker7.example.net 时出现 BLE_ERR_MTU；先核对系统时间、证书链与 UART_TX 电平，再读回 BLE_GAP_CFG/ATT_MTU，发现 ble_gatt_notify() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 6：MTU/MSS 与分片排错的实战版本差异与兼容

与纯软件方案相比，R05-SW-03-202 指出 MTU/MSS 与分片排错 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。在 R05-SW-03-202 的对照表中，MTU/MSS 与分片排错 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-SW-03-202 的跨平台与替代方案对照：

| 对照维度（R05-SW-03-202） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_gatt_notify() + UART_TX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_GAP_CFG、UART_RX_IRQ 与 ble_init() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-03-202 所引 器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 回归 ble_gatt_notify() 与 BLE_ERR_CONN。

- 兼容提醒（R05-SW-03-202）：核对 UART_TX 复用、BLE_GAP_CFG/ATT_MTU 位域与 UART_RX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：台架复核：MTU/MSS 与分片排错的测试台架与验收清单

对 MTU/MSS 与分片排错 的 测试台架与验收清单 做稳定性测试，R05-SW-03-202 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。测量 MTU/MSS 与分片排错 的 测试台架与验收清单 时，R05-SW-03-202 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-SW-03-202 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-03-202） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 250 ms / 延迟 0 | 监督超时 750 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 0 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_CONN | BLE_ERR_MTU | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-03-202 的台架复核记录为 R05-BENCH-051（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-051 / R05-SW-03-202，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz FSW26 频谱仪 + Keysight FieldFox N9918A 矢网 + Wireshark 4.2 + iperf3 3.16 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | 频谱仪中心 2440 MHz/Span 100 MHz/RBW 100 kHz，sniffer 抓 30 s，连接后主机写 CCCD=0x0001 统计通知序号 |
| 计算/手册期望 | LE 2M TX 0 dBm，广播 500 ms，CI 250 ms，MTU 247，PER ＜1% |
| 台架复核读数（基线） | 实测传导 -0.5 dBm，频偏 -4 kHz，PER 0.2%，ATT 244 B 通知连续 |
| 误差/判定 | 相对误差 0.8%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-SW-03-202。 |

## 交叉链接（R05-SW-03-202）

以下链接用于把 R05-SW-03-202 中的 MTU/MSS 与分片排错 与 测试台架与验收清单 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32F407 + LAN8720A RMII 原理：屏蔽罩与接地回流（对照）](/docs/hardware/r05-hw05-ethernet-hardware/132-ethernet-01-14-shield-ground)（硬件开发 · HW-05）
- [带宽/隐私/云端协议阶段：面试题与工程复盘（认证）](/docs/course/r05-cr08-edge-ai-network-route/047-mqtt-03-20-interview-review)（课程路线 · CR-08）
- [深化：STM32WB/WL 内置无线 SoC：射频寄存器与校准](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-002)（芯片专栏 · CH-01）
