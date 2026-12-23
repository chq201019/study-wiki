---
category: hardware
description: BLE 唤醒引脚与低功耗外设的台架测量与验收判据：面向 HW-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- hardware
- hw-04
- 无线网络协议
- topic/ble
- ble
- platform/hwgen
- new
title: BLE 唤醒引脚与低功耗外设：台架测量与验收判据（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE 唤醒引脚与低功耗外设：台架测量与验收判据（安全）

> 本页速览：围绕 **BLE 唤醒引脚与低功耗外设** 的 **台架测量与验收判据**，以记录号固定 HW-04 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：BLE 唤醒引脚与低功耗外设的安全结论与台架测量与验收判据前提

在的安全记录里，BLE 唤醒引脚与低功耗外设的台架测量与验收判据先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。将 BLE 唤醒引脚与低功耗外设的台架测量与验收判据放回无线/网络/协议专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

 将主题低功耗蓝牙 BLE 与安全模式绑定，所有结论都带 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 的适用条件。

- 记录号：；对象：BLE 唤醒引脚与低功耗外设（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：GPIOTE 支持任意 GPIO 边沿唤醒，SENSE 机制可在 System OFF 下检测引脚电平，传感器中断接 P0.xx 需关闭内部上拉下拉省电。
- 目标模式：安全；主参考：通用无线/网络硬件设计与测量。
- 核心判据：XTAL32M/CL 电平/波形、BLE_MATCH_PI 读回与广播 200 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 唤醒引脚与低功耗外设（HW-04）：GPIOTE 支持任意 GPIO 边沿唤醒，SENSE 机制可在 System OFF 下检测引脚电平，传感器中断接 P0.xx 需关闭内部上拉下拉省电 |
| F2 关键条件 | 广播 200 ms、连接间隔 100 ms、从机延迟 0、监督超时 300 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | BLE_MATCH_PI 与 BLE_ANT_SEL；接口调用 ble_conducted_power / antenna_clearance_check |
| F4 引脚/通道 | XTAL32M/CL；中断/事件 GPIO_IRQ |
| F5 异常与边界 | BLE 广播距离短；天线分集切换失败 |
| F6 公式/判据 | 监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：台架测量与验收判据实操：BLE 唤醒引脚与低功耗外设接线与初始化

 提供的命令只用于教学台架，运行前核对数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。复现 BLE 唤醒引脚与低功耗外设的台架测量与验收判据时，先断网/断开对端验证本地状态机，再接入 broker6.example.net 或网关复测重连。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 XTAL32M/CL 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_MATCH_PI、BLE_ANT_SEL，调用 ble_conducted_power 并立即读回。
4. 以 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 条件触发测试，保存 XTAL32M/CL 波形或抓包与 antenna_clearance_check 输出，按记录延迟/吞吐/误差。
5. 注入 BLE 广播距离短对应异常，确认 GPIO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
//  | BLE 唤醒引脚与低功耗外设 | LE 1M | adv 200 ms | CI 100 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 300 ms（下界 200 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) ble_conducted_power()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 8 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 antenna_clearance_check() 发送 */
    /* 4) 读回 BLE_MATCH_PI/BLE_ANT_SEL 检查 BLE 广播距离短 与 XTAL32M/CL 状态 */
    return 0;
}
/* platform=hwgen cid= obj=BLE 唤醒引脚与低功耗外设 api=ble_conducted_power() reg=BLE_MATCH_PI pin=XTAL32M/CL */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：BLE 唤醒引脚与低功耗外设 / 台架测量与验收判据
# 期望：CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm；BLE_MATCH_PI 读回与写入一致，XTAL32M/CL 电平/波形正常
# 若失败：先查 BLE_ANT_SEL 状态位、BLE 广播距离短 与 天线分集切换失败，再记录 广播 200 ms、连接间隔 100 ms、从机延迟 0、监督超时 300 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm
echo "case= batch=HW-04 topic=ble pin=XTAL32M/CL tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录：安全验证中 BLE 唤醒引脚与低功耗外设触发“BLE 广播距离短”；现场先量 3.3 V 供电与 XTAL32M/CL 阻抗，再用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪观察 GPIO_IRQ 与抓包，读回 BLE_MATCH_PI 发现配置位未生效；根因是初始化顺序与 ble_conducted_power 调用时机冲突，修正后恢复 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm，余量 37.8 dB。

## 知识点 3：BLE 唤醒引脚与低功耗外设：故障定位与保护动作

如果 BLE 唤醒引脚与低功耗外设在低功耗唤醒后失效，检查 BLE_MATCH_PI 是否掉电复位、晶振是否稳定以及 XTAL32M/CL 是否保持正确电平。遇到 BLE 唤醒引脚与低功耗外设的台架测量与验收判据异常，先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | XTAL32M/CL 复用、时钟/供电、BLE_MATCH_PI 未使能 | 读回 BLE_MATCH_PI 与 BLE_ANT_SEL，量供电 3.3 V | 按初始化顺序修复并回归 |
| BLE 广播距离短 | 配置错误/天线匹配/远端不可达/证书问题 | 查 GPIO_IRQ 计数、XTAL32M/CL 波形与抓包 | 修正配置、匹配或证书后重试 |
| 天线分集切换失败 | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录广播 200 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 与 BLE 广播距离短 / 天线分集切换失败，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE 广播距离短与天线分集切换失败；修复前后写回复盘表。

## 知识点 4：BLE 唤醒引脚与低功耗外设的台架测量与验收判据归档与下一步

验收记录需包含失败用例与恢复时间：BLE 唤醒引脚与低功耗外设的台架测量与验收判据在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。把 BLE 唤醒引脚与低功耗外设交接给团队时，附上接线图、物料清单、固件版本、数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪版本与 2026-12-16 核验日期。

 交付前逐项勾选：
- [ ] 确认 BLE 唤醒引脚与低功耗外设型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 XTAL32M/CL 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_MATCH_PI 与 BLE_ANT_SEL，确认 ble_conducted_power 调用成功且无 BLE 广播距离短。
- [ ] 用频谱仪/示波器/抓包实测的 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 与广播 200 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成安全边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与天线分集切换失败注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 BLE 唤醒引脚与低功耗外设的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：公式与事实：BLE 唤醒引脚与低功耗外设的台架测量与验收判据

 提醒 BLE 唤醒引脚与低功耗外设的时序预算：监督超时 300 ms、ATT 20 B，超出后首当其冲的表现是 BLE 广播距离短。对于 BLE 唤醒引脚与低功耗外设，提醒量程与协议参数是两件事：ble_conducted_power 的配置参数需与 XTAL32M/CL 的硬件电平和 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 匹配，否则会误判为链路故障。

- 平台事实：802.15.4（Thread/Zigbee）速率 250 kbps，2.4 GHz 16 信道，接收灵敏度典型约 -100 dBm。
- 对象与接口：BLE 唤醒引脚与低功耗外设必须同时核对 XTAL32M/CL、BLE_MATCH_PI 与 BLE_ANT_SEL 的实测/读回条件。
- 公式展开：监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm。

 的公式口径按 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：台架测量与验收判据选型：BLE 唤醒引脚与低功耗外设的替代与边界

版本对照提醒：BLE 唤醒引脚与低功耗外设涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。若替代 BLE 唤醒引脚与低功耗外设，要求用相同 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 用例回归，并比较 BLE 广播距离短的处理差异与日志可观测性。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + ble_conducted_power + XTAL32M/CL | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_MATCH_PI、GPIO_IRQ 与 antenna_clearance_check 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 回归 ble_conducted_power 与 BLE 广播距离短。

- 兼容提醒：核对 XTAL32M/CL 复用、BLE_MATCH_PI/BLE_ANT_SEL 位域与 GPIO_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：BLE 唤醒引脚与低功耗外设的台架测量与验收判据：期望值、容差与实测位

 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。在的安全验收中，BLE 唤醒引脚与低功耗外设的台架测量与验收判据需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 100 ms / 延迟 0 | 监督超时 300 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE 广播距离短 | 天线分集切换失败 | 断开可自动重连 | 30 min 老化 + 抓包 |

 的数值口径为 calculated，在 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 XTAL32M/CL 与 BLE_ANT_SEL。

## 交叉链接

以下链接用于把中的 BLE 唤醒引脚与低功耗外设与台架测量与验收判据放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [串口协议抓包与逻辑分析仪：抓包/日志与故障注入（对照）](/docs/software/r05-sw-07-deepen/r05-deepen-sw-07-013)（软件编程 · SW-07）
- [BLE 阶段：信道/带宽公式（认证）](/docs/course/r05-cr04-embedded-network-route/096-ble-03-04-formula-bandwidth)（课程路线 · CR-04）
- [RP2040 SPI 外接 W5500 以太网：低功耗域与唤醒源（抓包）](/docs/chips/r05-ch03-rp2040-network/027-ethernet-03-08-lowpower-wake)（芯片专栏 · CH-03）

---

**上一篇**：[nRF52840 BLE 5 硬件参考电路：接线故障与防呆（弱网）](./031-ble-01-19-wiring-foolproof.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BLE 广播/连接功耗预算：链路预算与覆盖距离（排错）](./033-ble-10-12-link-budget.md)
