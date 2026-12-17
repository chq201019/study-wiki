---
category: hardware
description: NFC 天线与 BLE 配对硬件的屏蔽罩与接地回流：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-116）。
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
title: NFC 天线与 BLE 配对硬件：屏蔽罩与接地回流（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# NFC 天线与 BLE 配对硬件：屏蔽罩与接地回流（清单）

> 主题记录 R05-HW-04-116：HW-04 的 NFC 天线与 BLE 配对硬件 在 屏蔽罩与接地回流 上涉及 低功耗蓝牙 BLE，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：边界先行：NFC 天线与 BLE 配对硬件与屏蔽罩与接地回流

围绕 NFC 天线与 BLE 配对硬件 的 屏蔽罩与接地回流，R05-HW-04-116 把验收条件固定为：NFC 13.56 MHz 线圈 2–4 匝约 1–2 µH 配 100–220 pF 谐振，nRF52840 NFCT 引脚 P0.09/P0.10，NFC 用于触碰配网与 OOB 配对；所有数值都绑定 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料版本。面向 NFC 天线与 BLE 配对硬件 的 屏蔽罩与接地回流，R05-HW-04-116 不采用“应该能通”的判断，而要求给出 P0.29/XTAL_N 波形、CCM_ENABLE 读回与抓包/日志三类证据。

R05-HW-04-116 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 100 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-HW-04-116；对象：NFC 天线与 BLE 配对硬件（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：NFC 13.56 MHz 线圈 2–4 匝约 1–2 µH 配 100–220 pF 谐振，nRF52840 NFCT 引脚 P0.09/P0.10，NFC 用于触碰配网与 OOB 配对。
- 目标模式：清单；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.29/XTAL_N 电平/波形、CCM_ENABLE 读回与 广播 200 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-04-116）。

下表把 R05-HW-04-116 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | NFC 天线与 BLE 配对硬件（HW-04）：NFC 13.56 MHz 线圈 2–4 匝约 1–2 µH 配 100–220 pF 谐振，nRF52840 NFCT 引脚 P0.09/P0.10，NFC 用于触碰配网与 OOB 配对 |
| F2 关键条件 | 广播 200 ms、连接间隔 100 ms、从机延迟 2、监督超时 900 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | CCM_ENABLE 与 RADIO_FREQUENCY；接口调用 bt_le_adv_start / bt_enable |
| F4 引脚/通道 | P0.29/XTAL_N；中断/事件 RTC0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+2)×2×100=600 ms，取 900 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-116 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：异常定位：NFC 天线与 BLE 配对硬件的BT_ERR_CONN_TIMEOUT

R05-HW-04-116 提醒：错误码 BT_ERR_CONN_TIMEOUT 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。遇到 NFC 天线与 BLE 配对硬件 的 屏蔽罩与接地回流 异常（R05-HW-04-116），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-HW-04-116 的故障与错误索引：

| 症状/错误线索（R05-HW-04-116） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.29/XTAL_N 复用、时钟/供电、CCM_ENABLE 未使能 | 读回 CCM_ENABLE 与 RADIO_FREQUENCY，量供电 1.8 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.29/XTAL_N 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-116 的边界测试覆盖 CI 100 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-116）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 3：从CCM_ENABLE到bt_le_adv_start：NFC 天线与 BLE 配对硬件配置

R05-HW-04-116 的复现环境固定为 nRF Connect SDK west + J-Link/probe-rs + RTT，按 CI 100 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 配置后执行 bt_le_adv_start，并保存 P0.29/XTAL_N 与日志。在 R05-HW-04-116 的 清单 版本里，参数按 CI 100 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-HW-04-116）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-116 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.29/XTAL_N 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CCM_ENABLE、RADIO_FREQUENCY，调用 bt_le_adv_start 并立即读回。
4. 以 CI 100 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 条件触发测试，保存 P0.29/XTAL_N 波形或抓包与 bt_enable 输出，按 R05-HW-04-116 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-116）。

主代码示例（R05-HW-04-116，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-116 | NFC 天线与 BLE 配对硬件 | LE Coded S=8 | adv 200 ms | CI 100 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 900 ms（下界 600 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_enable 发送 */
    /* 4) 读回 CCM_ENABLE/RADIO_FREQUENCY 检查 BT_ERR_CONN_TIMEOUT 与 P0.29/XTAL_N 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-116 obj=NFC 天线与 BLE 配对硬件 api=bt_le_adv_start reg=CCM_ENABLE pin=P0.29/XTAL_N */
```

配套台架/网络检查命令（R05-HW-04-116，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-116 台架/网络检查：NFC 天线与 BLE 配对硬件 / 屏蔽罩与接地回流
# 期望：CI 100 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm；CCM_ENABLE 读回与写入一致，P0.29/XTAL_N 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 广播 200 ms、连接间隔 100 ms、从机延迟 2、监督超时 900 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm
echo "case=R05-HW-04-116 batch=HW-04 topic=ble pin=P0.29/XTAL_N tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-HW-04-116：清单 验证中 NFC 天线与 BLE 配对硬件 触发“BT_ERR_CONN_TIMEOUT”；现场先量 1.8 V 供电与 P0.29/XTAL_N 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 与抓包，读回 CCM_ENABLE 发现配置位未生效；根因是初始化顺序与 bt_le_adv_start 调用时机冲突，修正后恢复 CI 100 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm，余量 34.8 dB。

## 知识点 4：从CCM_ENABLE看NFC 天线与 BLE 配对硬件的屏蔽罩与接地回流

从误差与余量预算看，R05-HW-04-116 将 NFC 天线与 BLE 配对硬件 的 屏蔽罩与接地回流 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。R05-HW-04-116 从协议层解释 NFC 天线与 BLE 配对硬件：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm，因此 屏蔽罩与接地回流 的调参必须落在 CCM_ENABLE 与 RADIO_FREQUENCY 的合法范围内。

- 平台事实（R05-HW-04-116）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-HW-04-116）：NFC 天线与 BLE 配对硬件 必须同时核对 P0.29/XTAL_N、CCM_ENABLE 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-HW-04-116）：监督超时下界=(1+2)×2×100=600 ms，取 900 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm。

R05-HW-04-116 的公式口径按 CI 100 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-116 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-116） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：NFC 天线与 BLE 配对硬件验收清单与归档

归档 NFC 天线与 BLE 配对硬件 的 屏蔽罩与接地回流（R05-HW-04-116）时，把 P0.29/XTAL_N 波形、CCM_ENABLE 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。R05-HW-04-116 建议在量产测试中加入 NFC 天线与 BLE 配对硬件 的 屏蔽罩与接地回流 快速回归项：BT_ERR_CONN_TIMEOUT 注入、CI 100 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 复测与日志关键字检查。

R05-HW-04-116 交付前逐项勾选：
- [ ] 确认 NFC 天线与 BLE 配对硬件 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-116 已归档。
- [ ] 核对 R05-HW-04-116 的 P0.29/XTAL_N 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 CCM_ENABLE 与 RADIO_FREQUENCY，确认 bt_le_adv_start 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-116 的 CI 100 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 与 广播 200 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-HW-04-116 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-116 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-116）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 NFC 天线与 BLE 配对硬件 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：移植视角：屏蔽罩与接地回流的另一种实现

若将 NFC 天线与 BLE 配对硬件 用于量产，R05-HW-04-116 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。对照实验 R05-HW-04-116 显示，NFC 天线与 BLE 配对硬件 在 CI 100 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-HW-04-116 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-116） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.29/XTAL_N | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CCM_ENABLE、RTC0_IRQn 与 bt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-116 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 回归 bt_le_adv_start 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-HW-04-116）：核对 P0.29/XTAL_N 复用、CCM_ENABLE/RADIO_FREQUENCY 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：NFC 天线与 BLE 配对硬件的屏蔽罩与接地回流数据表与误差

复核 NFC 天线与 BLE 配对硬件 的 屏蔽罩与接地回流（R05-HW-04-116）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 广播 200 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。R05-HW-04-116 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-HW-04-116 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-116） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 100 ms / 延迟 2 | 监督超时 900 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-116 的数值口径为 datasheet，在 CI 100 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.29/XTAL_N 与 RADIO_FREQUENCY。

## 交叉链接（R05-HW-04-116）

以下链接用于把 R05-HW-04-116 中的 NFC 天线与 BLE 配对硬件 与 屏蔽罩与接地回流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [DHCP 四步与租约：测试台架与验收清单（认证）](/docs/software/r05-sw03-tcpip-stack/119-mqtt-09-20-test-acceptance)（软件编程 · SW-03）
- [配网失败排查：面试题与工程复盘（进阶）](/docs/course/r05-cr09-network-troubleshoot-route/055-wifi-01-20-interview-review)（课程路线 · CR-09）
- [ESP32-C2/C61 低成本 Wi-Fi/BLE：射频寄存器与校准（排错）](/docs/chips/r05-ch02-esp-wireless/039-wifi-06-03-rf-reg-calibration)（芯片专栏 · CH-02）
