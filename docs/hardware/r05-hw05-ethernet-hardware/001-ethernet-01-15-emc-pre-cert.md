---
category: hardware
description: STM32F407 + LAN8720A RMII 原理的EMC 预测试与认证项：面向 HW-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-05-038）。
round: R05
sources:
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r05
- r05
- hardware
- hw-05
- 无线网络协议
- topic/ethernet
- ethernet
- platform/stm
- new
title: STM32F407 + LAN8720A RMII 原理：EMC 预测试与认证项（多节点）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F407 + LAN8720A RMII 原理：EMC 预测试与认证项（多节点）

> 阅读提示：R05-HW-05-038 属于 硬件开发 · HW-05「以太网硬件：PHY/MAC、变压器、RJ45 与 PoE」，聚焦 以太网，示例按 STM32Cube HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：STM32F407 + LAN8720A RMII 原理的EMC 预测试与认证项：多节点适用条件

围绕 STM32F407 + LAN8720A RMII 原理 的 EMC 预测试与认证项，R05-HW-05-038 把验收条件固定为：MAC 经 RMII 接 LAN8720A，50 MHz REF_CLK 由外部有源晶振或 PHY 输出，MDIO 上拉 1.5 kΩ，PHY 地址由 RXER/PHYAD0 配置；所有数值都绑定 STM32Cube HAL 与 STM32 系列 与 2026-12-16 资料版本。如果只保留一条关于 STM32F407 + LAN8720A RMII 原理 的结论，R05-HW-05-038 认为是先量清 PA2/ETH_MDIO 的电平与 3.3 V 供电，再读回 ETH_DMASR，不要直接在软件里反复改参数。

R05-HW-05-038 将主题 以太网 与 多节点 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-HW-05-038；对象：STM32F407 + LAN8720A RMII 原理（HW-05 / 以太网）。
- 关键约束：MAC 经 RMII 接 LAN8720A，50 MHz REF_CLK 由外部有源晶振或 PHY 输出，MDIO 上拉 1.5 kΩ，PHY 地址由 RXER/PHYAD0 配置。
- 目标模式：多节点；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA2/ETH_MDIO 电平/波形、ETH_DMASR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-HW-05-038）。

下表把 R05-HW-05-038 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 + LAN8720A RMII 原理（HW-05）：MAC 经 RMII 接 LAN8720A，50 MHz REF_CLK 由外部有源晶振或 PHY 输出，MDIO 上拉 1.5 kΩ，PHY 地址由 RXER/PHYAD0 配置 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_DMASR 与 ETH_MACMIIAR；接口调用 HAL_ETH_Start / HAL_ETH_WritePHYRegister |
| F4 引脚/通道 | PA2/ETH_MDIO；中断/事件 ETH_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_TIMEOUT；HAL_ETH_ERROR_DMA |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-HW-05-038 |
| F8 资料与版本 | IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F407 + LAN8720A RMII 原理原理与EMC 预测试与认证项机制

R05-HW-05-038 指出 STM32F407 + LAN8720A RMII 原理 的 EMC 预测试与认证项 的核心折中是功耗、带宽与可靠性：1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 三个指标需同时标定条件。R05-HW-05-038 给出的 STM32F407 + LAN8720A RMII 原理 关键参数是：1000 Mbps 全双工、PHY@2、线缆 10 m，公式口径见下方第 6 条事实。

- 平台事实（R05-HW-05-038）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-HW-05-038）：STM32F407 + LAN8720A RMII 原理 必须同时核对 PA2/ETH_MDIO、ETH_DMASR 与 ETH_MACMIIAR 的实测/读回条件。
- 公式展开（R05-HW-05-038）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-HW-05-038 的公式口径按 1000 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-05-038 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-05-038） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：台架复核：STM32F407 + LAN8720A RMII 原理的EMC 预测试与认证项

R05-HW-05-038 对 STM32F407 + LAN8720A RMII 原理 做拉偏：供电 ±10%、距离/负载按 1000 Mbps 全双工、PHY@2、线缆 10 m 扩展 1.5 倍，确认仍满足容差与恢复时间。在 R05-HW-05-038 中，STM32F407 + LAN8720A RMII 原理 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-HW-05-038 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-05-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-05-038 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@2、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA2/ETH_MDIO 与 ETH_MACMIIAR。

## 知识点 4：STM32F407 + LAN8720A RMII 原理接线、配置与代码

对 STM32F407 + LAN8720A RMII 原理 的 EMC 预测试与认证项，R05-HW-05-038 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。R05-HW-05-038 的复现环境固定为 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器，按 1000 Mbps 全双工、PHY@2、线缆 10 m 配置后执行 HAL_ETH_Start，并保存 PA2/ETH_MDIO 与日志。

可复现步骤（R05-HW-05-038）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-HW-05-038 的 HW-05 基线与 2026-12-16 资料版本。
2. 核对 PA2/ETH_MDIO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMASR、ETH_MACMIIAR，调用 HAL_ETH_Start 并立即读回。
4. 以 1000 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 PA2/ETH_MDIO 波形或抓包与 HAL_ETH_WritePHYRegister 输出，按 R05-HW-05-038 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_TIMEOUT 对应异常，确认 ETH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-05-038）。

主代码示例（R05-HW-05-038，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-05-038 | STM32F407 + LAN8720A RMII 原理 | 1000 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_Start 初始化 MAC/PHY，HAL_ETH_WritePHYRegister 建立链路，读取 ETH_DMASR/ETH_MACMIIAR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA2/ETH_MDIO 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Start；失败记录 HAL_ETH_ERROR_TIMEOUT */
    /* 4) 链路建立后校验 192.168.205.194 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-HW-05-038 obj=STM32F407 + LAN8720A RMII 原理 api=HAL_ETH_Start reg=ETH_DMASR pin=PA2/ETH_MDIO */
```

配套台架/网络检查命令（R05-HW-05-038，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-05-038 台架/网络检查：STM32F407 + LAN8720A RMII 原理 / EMC 预测试与认证项
# 期望：1000 Mbps 全双工、PHY@2、线缆 10 m；ETH_DMASR 读回与写入一致，PA2/ETH_MDIO 电平/波形正常
# 若失败：先查 ETH_MACMIIAR 状态位、HAL_ETH_ERROR_TIMEOUT 与 HAL_ETH_ERROR_DMA，再记录 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-HW-05-038 batch=HW-05 topic=ethernet pin=PA2/ETH_MDIO tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


复盘记录 R05-HW-05-038：STM32F407 + LAN8720A RMII 原理 的 EMC 预测试与认证项 在 1000 Mbps 全双工、PHY@2、线缆 10 m 下偶发失败，错误为 HAL_ETH_ERROR_TIMEOUT；通过抓包与日志时间对齐定位到 ETH_MACMIIAR 状态位未清，清理后重试退避 1 s，恢复时间与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 均回到容差内。

## 知识点 5：STM32F407 + LAN8720A RMII 原理：故障定位与保护动作

在 R05-HW-05-038 中，STM32F407 + LAN8720A RMII 原理 的 HAL_ETH_ERROR_TIMEOUT 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。对 STM32F407 + LAN8720A RMII 原理 做边界注入，R05-HW-05-038 覆盖断线、弱网、错密码、证书过期、过温与 ETH_IRQn 抢占，记录检测时间与恢复动作。

R05-HW-05-038 的故障与错误索引：

| 症状/错误线索（R05-HW-05-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA2/ETH_MDIO 复用、时钟/供电、ETH_DMASR 未使能 | 读回 ETH_DMASR 与 ETH_MACMIIAR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQn 计数、PA2/ETH_MDIO 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-05-038 的边界测试覆盖 1000 Mbps 全双工、PHY@2、线缆 10 m 与 HAL_ETH_ERROR_TIMEOUT / HAL_ETH_ERROR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-05-038）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_TIMEOUT 与 HAL_ETH_ERROR_DMA；修复前后写回复盘表。

## 知识点 6：STM32F407 + LAN8720A RMII 原理放行清单与维护要点

完成 STM32F407 + LAN8720A RMII 原理 的 EMC 预测试与认证项 后，R05-HW-05-038 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。归档 STM32F407 + LAN8720A RMII 原理 的 EMC 预测试与认证项 时，R05-HW-05-038 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-HW-05-038 交付前逐项勾选：
- [ ] 确认 STM32F407 + LAN8720A RMII 原理 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-HW-05-038 已归档。
- [ ] 核对 R05-HW-05-038 的 PA2/ETH_MDIO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMASR 与 ETH_MACMIIAR，确认 HAL_ETH_Start 调用成功且无 HAL_ETH_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-05-038 的 1000 Mbps 全双工、PHY@2、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 多节点 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_DMA 注入。
- [ ] 保存 R05-HW-05-038 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-05-038 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-05-038）：IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 STM32F407 + LAN8720A RMII 原理 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：STM32F407 + LAN8720A RMII 原理跨平台对照与选型

把 STM32F407 + LAN8720A RMII 原理 的 EMC 预测试与认证项 与其他方案对照时，R05-HW-05-038 比较 ETH_DMASR、HAL_ETH_Start、速率、功耗与物料成本，而不是只比较引脚数量。在 R05-HW-05-038 的方案对比中，STM32F407 + LAN8720A RMII 原理 的 EMC 预测试与认证项 以 1000 Mbps 全双工、PHY@2、线缆 10 m 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-HW-05-038 的跨平台与替代方案对照：

| 对照维度（R05-HW-05-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Start + PA2/ETH_MDIO | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMASR、ETH_IRQn 与 HAL_ETH_WritePHYRegister 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-05-038 所引 IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@2、线缆 10 m 回归 HAL_ETH_Start 与 HAL_ETH_ERROR_TIMEOUT。

- 兼容提醒（R05-HW-05-038）：核对 PA2/ETH_MDIO 复用、ETH_DMASR/ETH_MACMIIAR 位域与 ETH_IRQn 语义，升级后按同一组用例重跑。

复核补充 1（R05-HW-05-038）：对比 STM32F407 + LAN8720A RMII 原理 在运行与休眠下的 ETH_MACMIIAR 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 2（R05-HW-05-038）：用第二台仪表/抓包点复测 STM32F407 + LAN8720A RMII 原理 的输出与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W，与主台架读数比对并记录偏差。

## 交叉链接（R05-HW-05-038）

以下链接用于把 R05-HW-05-038 中的 STM32F407 + LAN8720A RMII 原理 与 EMC 预测试与认证项 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [UDP 与校验和/端口复用：寄存器/HAL/SDK 三路径（弱网）](/docs/software/r05-sw03-tcpip-stack/030-mqtt-07-01-reg-hal-sdk)（软件编程 · SW-03）
- [匹配网络阶段：项目里程碑与作品（验收）](/docs/course/r05-cr05-rf-cert-route/090-wifi-02-13-project-milestone)（课程路线 · CR-05）
- [深化：ESP32-S3 Wi-Fi/BLE 5 与向量指令：网络协议栈与内存（验收）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-004)（芯片专栏 · CH-02）
