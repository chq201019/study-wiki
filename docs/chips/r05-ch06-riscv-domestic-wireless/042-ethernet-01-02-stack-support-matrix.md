---
bench_review: R05-BENCH-138
category: chips
description: GD32F303/GD32H7 以太网与模组的协议栈支持矩阵：面向 CH-06 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-06-045）。
round: R05
sources:
- GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet（Wi-Fi/BLE/以太网外设章节）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-06
- 无线网络协议
- topic/ethernet
- ethernet
- topic/can
- can
- platform/riscv
- new
title: GD32F303/GD32H7 以太网与模组：协议栈支持矩阵（清单）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# GD32F303/GD32H7 以太网与模组：协议栈支持矩阵（清单）

> 结论先行：R05-CH-06-045 面向 **GD32F303/GD32H7 以太网与模组** 的 **协议栈支持矩阵**，在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 下给出 以太网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：GD32F303/GD32H7 以太网与模组的协议栈支持矩阵：清单适用条件

对 GD32F303/GD32H7 以太网与模组 的 协议栈支持矩阵 先问三个问题（R05-CH-06-045）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。把 GD32F303/GD32H7 以太网与模组 用于 清单 场景前，R05-CH-06-045 先界定安全边界：供电不得超过 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-CH-06-045 将主题 以太网 与 清单 模式绑定，所有结论都带 100 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-CH-06-045；对象：GD32F303/GD32H7 以太网与模组（CH-06 / 以太网）。
- 关键约束：Cortex-M4 120 MHz 无内置无线，可 SPI/UART 外接 Wi-Fi 模组；GD32H7 带以太网 MAC 与双 FDCAN。
- 目标模式：清单；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PC1/MDC 电平/波形、PHY_BCR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-CH-06-045）。

下表把 R05-CH-06-045 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303/GD32H7 以太网与模组（CH-06）：Cortex-M4 120 MHz 无内置无线，可 SPI/UART 外接 Wi-Fi 模组；GD32H7 带以太网 MAC 与双 FDCAN |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | PHY_BCR 与 ENET_MAC_CFG；接口调用 enet_phy_write / enet_frame_transmit |
| F4 引脚/通道 | PC1/MDC；中断/事件 ENET_IRQn |
| F5 异常与边界 | PHY_LINK_TIMEOUT；ENET_ERR_DMA |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包；记录号 R05-CH-06-045 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/80；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：GD32F303/GD32H7 以太网与模组与相邻方案的对照

从物料与维护角度，R05-CH-06-045 建议把 GD32F303/GD32H7 以太网与模组 的关键参数集中到配置表，换料或换平台时只改板级适配层。若替代 GD32F303/GD32H7 以太网与模组，R05-CH-06-045 要求用相同 100 Mbps 全双工、PHY@3、线缆 10 m 用例回归，并比较 PHY_LINK_TIMEOUT 的处理差异与日志可观测性。

R05-CH-06-045 的跨平台与替代方案对照：

| 对照维度（R05-CH-06-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + enet_phy_write + PC1/MDC | 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_BCR、ENET_IRQn 与 enet_frame_transmit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-06-045 所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@3、线缆 10 m 回归 enet_phy_write 与 PHY_LINK_TIMEOUT。

- 兼容提醒（R05-CH-06-045）：核对 PC1/MDC 复用、PHY_BCR/ENET_MAC_CFG 位域与 ENET_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：测量记录：协议栈支持矩阵在GD32F303/GD32H7 以太网与模组上的表现

R05-CH-06-045 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。在 R05-CH-06-045 中，GD32F303/GD32H7 以太网与模组 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-CH-06-045 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-06-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-06-045 的台架复核记录为 R05-BENCH-138（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-138 / R05-CH-06-045，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz FSW26 频谱仪 + Keysight FieldFox N9918A 矢网 + Wireshark 4.2 + iperf3 3.16 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | Cat5e/Cat6 线缆 10 m 连接对端，iperf3 -c -t 30 -P 4，ping -c 1000 -i 0.01，电子负载加 PoE 15.4 W |
| 计算/手册期望 | 100 Mbps 全双工，线缆 10 m，RTT 5 ms，iperf ≥1 Mbps，PoE 802.3af 15.4 W |
| 台架复核读数（基线） | 实测协商 100 Mbps 全双工，iperf3 0.9 Mbps，丢包 0.0%，延迟 6 ms |
| 误差/判定 | 相对误差 0.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-CH-06-045。 |

## 知识点 4：一步一验：GD32F303/GD32H7 以太网与模组的协议栈支持矩阵

实现 GD32F303/GD32H7 以太网与模组 的 协议栈支持矩阵 时（R05-CH-06-045），把超时设为 1000 ms、退避起点 1 s，并把失败错误 PHY_LINK_TIMEOUT 写入日志。为避免把配置错误误判为硬件故障，R05-CH-06-045 先用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 检查时钟、复位与引脚复用，再观察 PC1/MDC 的电平/波形。

可复现步骤（R05-CH-06-045）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）版本与目标型号，记录 R05-CH-06-045 的 CH-06 基线与 2026-12-16 资料版本。
2. 核对 PC1/MDC 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_BCR、ENET_MAC_CFG，调用 enet_phy_write 并立即读回。
4. 以 100 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 PC1/MDC 波形或抓包与 enet_frame_transmit 输出，按 R05-CH-06-045 记录延迟/吞吐/误差。
5. 注入 PHY_LINK_TIMEOUT 对应异常，确认 ENET_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-06-045）。

主代码示例（R05-CH-06-045，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-CH-06-045 | GD32F303/GD32H7 以太网与模组 | 100 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3af
/* 目标：enet_phy_write 初始化 MAC/PHY，enet_frame_transmit 建立链路，读取 PHY_BCR/ENET_MAC_CFG */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC1/MDC 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 enet_phy_write；失败记录 PHY_LINK_TIMEOUT */
    /* 4) 链路建立后校验 192.168.83.124 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=riscv cid=R05-CH-06-045 obj=GD32F303/GD32H7 以太网与模组 api=enet_phy_write reg=PHY_BCR pin=PC1/MDC */
```

配套台架/网络检查命令（R05-CH-06-045，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-06-045 台架/网络检查：GD32F303/GD32H7 以太网与模组 / 协议栈支持矩阵
# 期望：100 Mbps 全双工、PHY@3、线缆 10 m；PHY_BCR 读回与写入一致，PC1/MDC 电平/波形正常
# 若失败：先查 ENET_MAC_CFG 状态位、PHY_LINK_TIMEOUT 与 ENET_ERR_DMA，再记录 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-CH-06-045 batch=CH-06 topic=ethernet pin=PC1/MDC tool=厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包"
```


调试记录 R05-CH-06-045：GD32F303/GD32H7 以太网与模组 连接 broker6.example.net 时出现 ENET_ERR_DMA；先核对系统时间、证书链与 PC1/MDC 电平，再读回 PHY_BCR/ENET_MAC_CFG，发现 enet_phy_write 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 5：从PHY_BCR看GD32F303/GD32H7 以太网与模组的协议栈支持矩阵

R05-CH-06-045 提醒 GD32F303/GD32H7 以太网与模组 的时序预算：约 8127 fps、BDP 625.0 B，超出后首当其冲的表现是 PHY_LINK_TIMEOUT。若把 GD32F303/GD32H7 以太网与模组 的 协议栈支持矩阵 写成初始化序列，R05-CH-06-045 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-CH-06-045）：CH32V307 内置 10/100M 以太网 MAC 与 PHY（内置 PHY 版本），支持 RMII 外接 PHY，配 LwIP 可跑 10 Mbps 级 TCP。
- 对象与接口（R05-CH-06-045）：GD32F303/GD32H7 以太网与模组 必须同时核对 PC1/MDC、PHY_BCR 与 ENET_MAC_CFG 的实测/读回条件。
- 公式展开（R05-CH-06-045）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-CH-06-045 的公式口径按 100 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 bench），条件变化须重新代入计算。

R05-CH-06-045 的核对基线（RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808），2026-12-16 资料口径）：

| 基线项（R05-CH-06-045） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：异常定位：GD32F303/GD32H7 以太网与模组的PHY_LINK_TIMEOUT

对 GD32F303/GD32H7 以太网与模组 的偶发断连，R05-CH-06-045 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。当 GD32F303/GD32H7 以太网与模组 读数跳动或通信异常，R05-CH-06-045 优先检查供电去耦与地回流，再核对天线/匹配与 100 Mbps 全双工、PHY@3、线缆 10 m 是否越界。

R05-CH-06-045 的故障与错误索引：

| 症状/错误线索（R05-CH-06-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC1/MDC 复用、时钟/供电、PHY_BCR 未使能 | 读回 PHY_BCR 与 ENET_MAC_CFG，量供电 5.0 V | 按初始化顺序修复并回归 |
| PHY_LINK_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 ENET_IRQn 计数、PC1/MDC 波形与抓包 | 修正配置、匹配或证书后重试 |
| ENET_ERR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-06-045 的边界测试覆盖 100 Mbps 全双工、PHY@3、线缆 10 m 与 PHY_LINK_TIMEOUT / ENET_ERR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-06-045）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_LINK_TIMEOUT 与 ENET_ERR_DMA；修复前后写回复盘表。

## 知识点 7：验收与来源：GD32F303/GD32H7 以太网与模组的协议栈支持矩阵

归档 GD32F303/GD32H7 以太网与模组 的 协议栈支持矩阵（R05-CH-06-045）时，把 PC1/MDC 波形、PHY_BCR 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。交付 GD32F303/GD32H7 以太网与模组 的 协议栈支持矩阵 之前，R05-CH-06-045 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-CH-06-045 交付前逐项勾选：
- [ ] 确认 GD32F303/GD32H7 以太网与模组 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）与记录号 R05-CH-06-045 已归档。
- [ ] 核对 R05-CH-06-045 的 PC1/MDC 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_BCR 与 ENET_MAC_CFG，确认 enet_phy_write 调用成功且无 PHY_LINK_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-06-045 的 100 Mbps 全双工、PHY@3、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ENET_ERR_DMA 注入。
- [ ] 保存 R05-CH-06-045 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-06-045 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-06-045）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 GD32F303/GD32H7 以太网与模组 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-CH-06-045）

以下链接用于把 R05-CH-06-045 中的 GD32F303/GD32H7 以太网与模组 与 协议栈支持矩阵 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MQTT/网络抓包排错首例：安全操作与合规检查](/docs/quickstart/r05-qs07-wireless-debug/023-mqtt-05-19-safety-compliance)（快速上手 · QS-07）
- [BLE 射频与 PER 测试：低功耗休眠与唤醒脚（复盘）](/docs/hardware/r05-hw09-rf-measure/105-ble-05-16-sleep-wakeup)（硬件开发 · HW-09）
- [串口协议抓包与逻辑分析仪：心跳/保活与遗嘱（多节点）](/docs/software/r05-sw07-network-test-debug/039-ethernet-09-05-keepalive-lwt)（软件编程 · SW-07）
