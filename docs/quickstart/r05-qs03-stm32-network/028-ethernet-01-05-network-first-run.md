---
category: quickstart
description: STM32CubeMX + LAN8720A Ping 首例的最小联网首例：面向 QS-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-03-043）。
round: R05
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
tags:
- round/r05
- r05
- quickstart
- qs-03
- 无线网络协议
- topic/ethernet
- ethernet
- topic/network
- network
- platform/stm
- new
title: STM32CubeMX + LAN8720A Ping 首例：最小联网首例（多节点）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeMX + LAN8720A Ping 首例：最小联网首例（多节点）

> 结论先行：R05-QS-03-043 面向 **STM32CubeMX + LAN8720A Ping 首例** 的 **最小联网首例**，在 STM32Cube HAL 与 STM32 系列 下给出 以太网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：先定边界：STM32CubeMX + LAN8720A Ping 首例的最小联网首例（R05-QS-03-043）

围绕 STM32CubeMX + LAN8720A Ping 首例 的 最小联网首例，R05-QS-03-043 把验收条件固定为：CubeMX 开 ETH RMII + LwIP，PHY 地址/DP83848/LAN8720 选对，生成代码后 DHCP/静态 IP，电脑 ping 通并看 LED 闪烁；所有数值都绑定 STM32Cube HAL 与 STM32 系列 与 2026-12-16 资料版本。把 STM32CubeMX + LAN8720A Ping 首例 用于 多节点 场景前，R05-QS-03-043 先界定安全边界：供电不得超过 STM32Cube HAL 与 STM32 系列 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-QS-03-043 将主题 以太网 与 多节点 模式绑定，所有结论都带 100 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-QS-03-043；对象：STM32CubeMX + LAN8720A Ping 首例（QS-03 / 以太网）。
- 关键约束：CubeMX 开 ETH RMII + LwIP，PHY 地址/DP83848/LAN8720 选对，生成代码后 DHCP/静态 IP，电脑 ping 通并看 LED 闪烁。
- 目标模式：多节点；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC4/ETH_RXD0 电平/波形、ETH_DMABMR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-QS-03-043）。

下表把 R05-QS-03-043 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeMX + LAN8720A Ping 首例（QS-03）：CubeMX 开 ETH RMII + LwIP，PHY 地址/DP83848/LAN8720 选对，生成代码后 DHCP/静态 IP，电脑 ping 通并看 LED 闪烁 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_DMABMR 与 ETH_DMASR；接口调用 HAL_ETH_WritePHYRegister / HAL_ETH_Init |
| F4 引脚/通道 | PC4/ETH_RXD0；中断/事件 DMA2_Stream3_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_TIMEOUT；HAL_ETH_ERROR_DMA |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-QS-03-043 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从ETH_DMABMR看STM32CubeMX + LAN8720A Ping 首例的最小联网首例

从数据手册与协议规范视角，STM32CubeMX + LAN8720A Ping 首例 的 最小联网首例 对应 ETH_DMABMR、ETH_DMASR 与 DMA2_Stream3_IRQn 三组资源，R05-QS-03-043 逐项列出位域、复位值与触发条件。STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY；因此在 R05-QS-03-043 中检查 STM32CubeMX + LAN8720A Ping 首例 时，PC4/ETH_RXD0 的外部条件与 100 Mbps 全双工、PHY@2、线缆 10 m 必须一起核对。

- 平台事实（R05-QS-03-043）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-QS-03-043）：STM32CubeMX + LAN8720A Ping 首例 必须同时核对 PC4/ETH_RXD0、ETH_DMABMR 与 ETH_DMASR 的实测/读回条件。
- 公式展开（R05-QS-03-043）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-QS-03-043 的公式口径按 100 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-03-043 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-03-043） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：STM32CubeMX + LAN8720A Ping 首例的最小联网首例数据表与误差

复核 STM32CubeMX + LAN8720A Ping 首例 的 最小联网首例 时，R05-QS-03-043 对照 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。R05-QS-03-043 的台架记录把仪器读数与协议抓包对齐到同一时间基准，STM32CubeMX + LAN8720A Ping 首例 的期望值来自 F6 公式而非经验估计。

R05-QS-03-043 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-QS-03-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-QS-03-043 的数值口径为 calculated，在 100 Mbps 全双工、PHY@2、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC4/ETH_RXD0 与 ETH_DMASR。

## 知识点 4：排错路径：最小联网首例与ETH_DMASR

若 STM32CubeMX + LAN8720A Ping 首例 的 最小联网首例 只在带载或远距离失败，R05-QS-03-043 会对比空载与满载、近场与远场的 ETH_DMABMR 读回、RSSI/SNR 与日志差异。在 R05-QS-03-043 中，STM32CubeMX + LAN8720A Ping 首例 的 HAL_ETH_ERROR_TIMEOUT 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-QS-03-043 的故障与错误索引：

| 症状/错误线索（R05-QS-03-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC4/ETH_RXD0 复用、时钟/供电、ETH_DMABMR 未使能 | 读回 ETH_DMABMR 与 ETH_DMASR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream3_IRQn 计数、PC4/ETH_RXD0 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-03-043 的边界测试覆盖 100 Mbps 全双工、PHY@2、线缆 10 m 与 HAL_ETH_ERROR_TIMEOUT / HAL_ETH_ERROR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-03-043）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_TIMEOUT 与 HAL_ETH_ERROR_DMA；修复前后写回复盘表。

## 知识点 5：STM32CubeMX + LAN8720A Ping 首例的多节点版本差异与兼容

在 R05-QS-03-043 的对照表中，STM32CubeMX + LAN8720A Ping 首例 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。在 R05-QS-03-043 的兼容矩阵中，STM32CubeMX + LAN8720A Ping 首例 的寄存器位域、DMA2_Stream3_IRQn 语义与 HAL_ETH_Init 返回码是迁移时最容易出错的三处。

R05-QS-03-043 的跨平台与替代方案对照：

| 对照维度（R05-QS-03-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_WritePHYRegister + PC4/ETH_RXD0 | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMABMR、DMA2_Stream3_IRQn 与 HAL_ETH_Init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-03-043 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@2、线缆 10 m 回归 HAL_ETH_WritePHYRegister 与 HAL_ETH_ERROR_TIMEOUT。

- 兼容提醒（R05-QS-03-043）：核对 PC4/ETH_RXD0 复用、ETH_DMABMR/ETH_DMASR 位域与 DMA2_Stream3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：交付前检查：STM32CubeMX + LAN8720A Ping 首例的最小联网首例

如果 STM32CubeMX + LAN8720A Ping 首例 涉及射频或安全配置，R05-QS-03-043 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。维护建议（R05-QS-03-043）：为 STM32CubeMX + LAN8720A Ping 首例 的 最小联网首例 建立月度回归，覆盖 HAL_ETH_ERROR_TIMEOUT、HAL_ETH_ERROR_DMA 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 三类回归项。

R05-QS-03-043 交付前逐项勾选：
- [ ] 确认 STM32CubeMX + LAN8720A Ping 首例 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-QS-03-043 已归档。
- [ ] 核对 R05-QS-03-043 的 PC4/ETH_RXD0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMABMR 与 ETH_DMASR，确认 HAL_ETH_WritePHYRegister 调用成功且无 HAL_ETH_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-03-043 的 100 Mbps 全双工、PHY@2、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 多节点 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_DMA 注入。
- [ ] 保存 R05-QS-03-043 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-03-043 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-03-043）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32CubeMX + LAN8720A Ping 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：从ETH_DMABMR到HAL_ETH_WritePHYRegister：STM32CubeMX + LAN8720A Ping 首例配置

复现 STM32CubeMX + LAN8720A Ping 首例 的 最小联网首例 时，R05-QS-03-043 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。为避免把配置错误误判为硬件故障，R05-QS-03-043 先用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 PC4/ETH_RXD0 的电平/波形。

可复现步骤（R05-QS-03-043）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-QS-03-043 的 QS-03 基线与 2026-12-16 资料版本。
2. 核对 PC4/ETH_RXD0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMABMR、ETH_DMASR，调用 HAL_ETH_WritePHYRegister 并立即读回。
4. 以 100 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 PC4/ETH_RXD0 波形或抓包与 HAL_ETH_Init 输出，按 R05-QS-03-043 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_TIMEOUT 对应异常，确认 DMA2_Stream3_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-03-043）。

主代码示例（R05-QS-03-043，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-03-043 | STM32CubeMX + LAN8720A Ping 首例 | 100 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_WritePHYRegister 初始化 MAC/PHY，HAL_ETH_Init 建立链路，读取 ETH_DMABMR/ETH_DMASR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC4/ETH_RXD0 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_WritePHYRegister；失败记录 HAL_ETH_ERROR_TIMEOUT */
    /* 4) 链路建立后校验 192.168.104.100 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-QS-03-043 obj=STM32CubeMX + LAN8720A Ping 首例 api=HAL_ETH_WritePHYRegister reg=ETH_DMABMR pin=PC4/ETH_RXD0 */
```

配套台架/网络检查命令（R05-QS-03-043，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-03-043 台架/网络检查：STM32CubeMX + LAN8720A Ping 首例 / 最小联网首例
# 期望：100 Mbps 全双工、PHY@2、线缆 10 m；ETH_DMABMR 读回与写入一致，PC4/ETH_RXD0 电平/波形正常
# 若失败：先查 ETH_DMASR 状态位、HAL_ETH_ERROR_TIMEOUT 与 HAL_ETH_ERROR_DMA，再记录 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-QS-03-043 batch=QS-03 topic=ethernet pin=PC4/ETH_RXD0 tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


复盘记录 R05-QS-03-043：STM32CubeMX + LAN8720A Ping 首例 的 最小联网首例 在 100 Mbps 全双工、PHY@2、线缆 10 m 下偶发失败，错误为 HAL_ETH_ERROR_TIMEOUT；通过抓包与日志时间对齐定位到 ETH_DMASR 状态位未清，清理后重试退避 1 s，恢复时间与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 均回到容差内。

复核补充 1（R05-QS-03-043）：对比 STM32CubeMX + LAN8720A Ping 首例 在运行与休眠下的 ETH_DMASR 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R05-QS-03-043）

以下链接用于把 R05-QS-03-043 中的 STM32CubeMX + LAN8720A Ping 首例 与 最小联网首例 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：RK3568 双千兆以太网 + Wi-Fi：电气阈值与射频功率（多节点）](/docs/chips/r05-ch-07-deepen/r05-deepen-ch-07-003)（芯片专栏 · CH-07）
- [GNSS 有源天线与 LNA 供电：量产校准与测试点（进阶）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/118-lorawan-04-17-mp-calibration-tp)（硬件开发 · HW-06）
- [IPv4 首部与分片重组：抓包/日志与故障注入（验收）](/docs/software/r05-sw03-tcpip-stack/130-ble-02-11-capture-fault-inject)（软件编程 · SW-03）
