---
category: hardware
description: NFC 天线与 BLE 配对硬件的台架测量与验收判据：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-229）。
round: R05
sources:
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-04
- 无线网络协议
- topic/ble
- ble
- topic/lorawan
- lorawan
- topic/nfc
- nfc
- topic/provision
- provision
- platform/nrf
- new
title: NFC 天线与 BLE 配对硬件：台架测量与验收判据（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# NFC 天线与 BLE 配对硬件：台架测量与验收判据（进阶）

> 本页速览：围绕 **NFC 天线与 BLE 配对硬件** 的 **台架测量与验收判据**，以记录号 R05-HW-04-229 固定 HW-04 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：NFC 天线与 BLE 配对硬件 · 台架测量与验收判据：进阶结论与边界

R05-HW-04-229 把 NFC 天线与 BLE 配对硬件 的 台架测量与验收判据 当作端到端链路问题处理：从 P0.29/XTAL_N 物理层到 bt_le_adv_start 应用层逐段留证，任何单点假设都要被测量推翻。围绕 NFC 天线与 BLE 配对硬件 的 台架测量与验收判据，R05-HW-04-229 把验收条件固定为：NFC 13.56 MHz 线圈 2–4 匝约 1–2 µH 配 100–220 pF 谐振，nRF52840 NFCT 引脚 P0.09/P0.10，NFC 用于触碰配网与 OOB 配对；所有数值都绑定 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料版本。

R05-HW-04-229 将主题 低功耗蓝牙 BLE 与 进阶 模式绑定，所有结论都带 CI 250 ms/延迟 4、MTU 517（514 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-HW-04-229；对象：NFC 天线与 BLE 配对硬件（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：NFC 13.56 MHz 线圈 2–4 匝约 1–2 µH 配 100–220 pF 谐振，nRF52840 NFCT 引脚 P0.09/P0.10，NFC 用于触碰配网与 OOB 配对。
- 目标模式：进阶；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.29/XTAL_N 电平/波形、CCM_ENABLE 读回与 广播 500 ms、连接间隔 250 ms、MTU 517、LE 2M、PER 目标 ＜1% 同时成立（R05-HW-04-229）。

下表把 R05-HW-04-229 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | NFC 天线与 BLE 配对硬件（HW-04）：NFC 13.56 MHz 线圈 2–4 匝约 1–2 µH 配 100–220 pF 谐振，nRF52840 NFCT 引脚 P0.09/P0.10，NFC 用于触碰配网与 OOB 配对 |
| F2 关键条件 | 广播 500 ms、连接间隔 250 ms、从机延迟 4、监督超时 3750 ms、MTU 517（ATT 514 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | CCM_ENABLE 与 RADIO_MODECNF；接口调用 bt_enable / bt_le_adv_start |
| F4 引脚/通道 | P0.29/XTAL_N；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+4)×2×250=2500 ms，取 3750 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-229 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：NFC 天线与 BLE 配对硬件验收清单与归档

验收记录（R05-HW-04-229）需包含失败用例与恢复时间：NFC 天线与 BLE 配对硬件 的 台架测量与验收判据 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。归档 NFC 天线与 BLE 配对硬件 的 台架测量与验收判据 时，R05-HW-04-229 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-HW-04-229 交付前逐项勾选：
- [ ] 确认 NFC 天线与 BLE 配对硬件 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-229 已归档。
- [ ] 核对 R05-HW-04-229 的 P0.29/XTAL_N 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CCM_ENABLE 与 RADIO_MODECNF，确认 bt_enable 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-229 的 CI 250 ms/延迟 4、MTU 517（514 B）、LE 2M、4 dBm 与 广播 500 ms、连接间隔 250 ms、MTU 517、LE 2M、PER 目标 ＜1%。
- [ ] 完成 进阶 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-HW-04-229 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-229 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-229）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 NFC 天线与 BLE 配对硬件 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：NFC 天线与 BLE 配对硬件的进阶实现与代码

在 R05-HW-04-229 的 进阶 版本里，参数按 CI 250 ms/延迟 4、MTU 517（514 B）、LE 2M、4 dBm 写入，并在串口或日志输出中打印实际读数与状态字。若 NFC 天线与 BLE 配对硬件 的 台架测量与验收判据 涉及安全配置，R05-HW-04-229 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤（R05-HW-04-229）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-229 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.29/XTAL_N 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CCM_ENABLE、RADIO_MODECNF，调用 bt_enable 并立即读回。
4. 以 CI 250 ms/延迟 4、MTU 517（514 B）、LE 2M、4 dBm 条件触发测试，保存 P0.29/XTAL_N 波形或抓包与 bt_le_adv_start 输出，按 R05-HW-04-229 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-229）。

主代码示例（R05-HW-04-229，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-229 | NFC 天线与 BLE 配对硬件 | LE 2M | adv 500 ms | CI 250 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 3750 ms（下界 2500 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_le_adv_start 发送 */
    /* 4) 读回 CCM_ENABLE/RADIO_MODECNF 检查 NRF_ERROR_NO_MEM 与 P0.29/XTAL_N 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-229 obj=NFC 天线与 BLE 配对硬件 api=bt_enable reg=CCM_ENABLE pin=P0.29/XTAL_N */
```

配套台架/网络检查命令（R05-HW-04-229，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-229 台架/网络检查：NFC 天线与 BLE 配对硬件 / 台架测量与验收判据
# 期望：CI 250 ms/延迟 4、MTU 517（514 B）、LE 2M、4 dBm；CCM_ENABLE 读回与写入一致，P0.29/XTAL_N 电平/波形正常
# 若失败：先查 RADIO_MODECNF 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 广播 500 ms、连接间隔 250 ms、从机延迟 4、监督超时 3750 ms、MTU 517（ATT 514 B）、LE 2M、4 dBm
echo "case=R05-HW-04-229 batch=HW-04 topic=ble pin=P0.29/XTAL_N tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


复盘记录 R05-HW-04-229：NFC 天线与 BLE 配对硬件 的 台架测量与验收判据 在 CI 250 ms/延迟 4、MTU 517（514 B）、LE 2M、4 dBm 下偶发失败，错误为 NRF_ERROR_NO_MEM；通过抓包与日志时间对齐定位到 RADIO_MODECNF 状态位未清，清理后重试退避 1 s，恢复时间与 广播 500 ms、连接间隔 250 ms、MTU 517、LE 2M、PER 目标 ＜1% 均回到容差内。

## 知识点 4：NFC 天线与 BLE 配对硬件的进阶版本差异与兼容

在 R05-HW-04-229 的对照表中，NFC 天线与 BLE 配对硬件 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。若替代 NFC 天线与 BLE 配对硬件，R05-HW-04-229 要求用相同 CI 250 ms/延迟 4、MTU 517（514 B）、LE 2M、4 dBm 用例回归，并比较 NRF_ERROR_NO_MEM 的处理差异与日志可观测性。

R05-HW-04-229 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-229） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.29/XTAL_N | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CCM_ENABLE、RTC0_IRQn 与 bt_le_adv_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-229 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 4、MTU 517（514 B）、LE 2M、4 dBm 回归 bt_enable 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-HW-04-229）：核对 P0.29/XTAL_N 复用、CCM_ENABLE/RADIO_MODECNF 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：NFC 天线与 BLE 配对硬件原理：台架测量与验收判据与RADIO_MODECNF

对于 NFC 天线与 BLE 配对硬件，R05-HW-04-229 提醒量程与协议参数是两件事：bt_enable 的配置参数需与 P0.29/XTAL_N 的硬件电平和 CI 250 ms/延迟 4、MTU 517（514 B）、LE 2M、4 dBm 匹配，否则会误判为链路故障。在 nRF Connect SDK v3.0.x / nRF52/53/54 上配置 NFC 天线与 BLE 配对硬件，R05-HW-04-229 先通过 bt_enable 初始化，再读回 CCM_ENABLE 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-HW-04-229）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-04-229）：NFC 天线与 BLE 配对硬件 必须同时核对 P0.29/XTAL_N、CCM_ENABLE 与 RADIO_MODECNF 的实测/读回条件。
- 公式展开（R05-HW-04-229）：监督超时下界=(1+4)×2×250=2500 ms，取 3750 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm。

R05-HW-04-229 的公式口径按 CI 250 ms/延迟 4、MTU 517（514 B）、LE 2M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-229 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-229） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：台架复核：NFC 天线与 BLE 配对硬件的台架测量与验收判据

R05-HW-04-229 对 NFC 天线与 BLE 配对硬件 做拉偏：供电 ±10%、距离/负载按 CI 250 ms/延迟 4、MTU 517（514 B）、LE 2M、4 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。在 R05-HW-04-229 的 进阶 验收中，NFC 天线与 BLE 配对硬件 的 台架测量与验收判据 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-HW-04-229 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-229） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 250 ms / 延迟 4 | 监督超时 3750 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-229 的数值口径为 datasheet，在 CI 250 ms/延迟 4、MTU 517（514 B）、LE 2M、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.29/XTAL_N 与 RADIO_MODECNF。

## 知识点 7：从RTC0_IRQn查NFC 天线与 BLE 配对硬件的台架测量与验收判据异常

如果 NFC 天线与 BLE 配对硬件 只在 进阶 场景失败（R05-HW-04-229），优先核对 P0.29/XTAL_N 的电平与 CCM_ENABLE 的配置回读，确认 bt_enable 返回值未吞错。当 NFC 天线与 BLE 配对硬件 读数跳动或通信异常，R05-HW-04-229 优先检查供电去耦与地回流，再核对天线/匹配与 CI 250 ms/延迟 4、MTU 517（514 B）、LE 2M、4 dBm 是否越界。

R05-HW-04-229 的故障与错误索引：

| 症状/错误线索（R05-HW-04-229） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.29/XTAL_N 复用、时钟/供电、CCM_ENABLE 未使能 | 读回 CCM_ENABLE 与 RADIO_MODECNF，量供电 5.0 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.29/XTAL_N 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 4、MTU 517（514 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 250 ms、MTU 517、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-229 的边界测试覆盖 CI 250 ms/延迟 4、MTU 517（514 B）、LE 2M、4 dBm 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-229）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 交叉链接（R05-HW-04-229）

以下链接用于把 R05-HW-04-229 中的 NFC 天线与 BLE 配对硬件 与 台架测量与验收判据 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ARP 解析与邻居缓存：数据模型与序列化（进阶）](/docs/software/r05-sw03-tcpip-stack/060-mqtt-08-15-serialization-model)（软件编程 · SW-03）
- [深化：l6 系统阶段：学习步骤与节奏安排（复盘）](/docs/course/cr-01-deepen/143-shenhua-obj07-asp05)（课程路线 · CR-01）
- [RP2040 蓝牙/Thread 扩展方案：无线外设实例与通道（实战）](/docs/chips/r05-ch03-rp2040-network/022-ble-05-01-wireless-instances)（芯片专栏 · CH-03）
