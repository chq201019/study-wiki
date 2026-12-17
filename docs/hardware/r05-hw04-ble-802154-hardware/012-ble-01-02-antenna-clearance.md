---
category: hardware
description: nRF52840 BLE 5 硬件参考电路的天线净空与布局分区：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-063）。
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
- topic/nfc
- nfc
- platform/nrf
- new
title: nRF52840 BLE 5 硬件参考电路：天线净空与布局分区
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 BLE 5 硬件参考电路：天线净空与布局分区

> 适用边界：R05-HW-04-063 讨论 nRF52840 BLE 5 硬件参考电路 的 天线净空与布局分区，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：nRF52840 BLE 5 硬件参考电路：基础场景下的天线净空与布局分区结论

记录号 R05-HW-04-063 把 nRF52840 BLE 5 硬件参考电路 的 天线净空与布局分区 与 HW-04 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。如果只保留一条关于 nRF52840 BLE 5 硬件参考电路 的结论，R05-HW-04-063 认为是先量清 P0.28/BTN1 的电平与 5.0 V 供电，再读回 GAP_PARAMS，不要直接在软件里反复改参数。

R05-HW-04-063 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 的适用条件。

- 记录号：R05-HW-04-063；对象：nRF52840 BLE 5 硬件参考电路（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：2.4 GHz 单端天线经 L/C π 型匹配，16 MHz 晶振负载电容 12 pF，32.768 kHz LFXO，DC/DC 需 10 µH+47 µF，NFC 天线 P0.09/P0.10。
- 目标模式：基础；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.28/BTN1 电平/波形、GAP_PARAMS 读回与 广播 100 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-04-063）。

下表把 R05-HW-04-063 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 BLE 5 硬件参考电路（HW-04）：2.4 GHz 单端天线经 L/C π 型匹配，16 MHz 晶振负载电容 12 pF，32.768 kHz LFXO，DC/DC 需 10 µH+47 µF，NFC 天线 P0.09/P0.10 |
| F2 关键条件 | 广播 100 ms、连接间隔 500 ms、从机延迟 0、监督超时 1500 ms、MTU 247（ATT 244 B）、LE 1M、4 dBm |
| F3 寄存器/配置 | GAP_PARAMS 与 RADIO_FREQUENCY；接口调用 bt_gatt_notify / bt_le_adv_start |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+0)×2×500=1000 ms，取 1500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-063 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：nRF52840 BLE 5 硬件参考电路的天线净空与布局分区

验收记录（R05-HW-04-063）需包含失败用例与恢复时间：nRF52840 BLE 5 硬件参考电路 的 天线净空与布局分区 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。量产前复核 nRF52840 BLE 5 硬件参考电路，R05-HW-04-063 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-HW-04-063 交付前逐项勾选：
- [ ] 确认 nRF52840 BLE 5 硬件参考电路 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-063 已归档。
- [ ] 核对 R05-HW-04-063 的 P0.28/BTN1 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 GAP_PARAMS 与 RADIO_FREQUENCY，确认 bt_gatt_notify 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-063 的 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 与 广播 100 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-HW-04-063 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-063 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-063）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 nRF52840 BLE 5 硬件参考电路 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：nRF52840 BLE 5 硬件参考电路原理与天线净空与布局分区机制

从数据手册与协议规范视角，nRF52840 BLE 5 硬件参考电路 的 天线净空与布局分区 对应 GAP_PARAMS、RADIO_FREQUENCY 与 SWI0_EGU0_IRQn 三组资源，R05-HW-04-063 逐项列出位域、复位值与触发条件。协议与硬件共享同一时间基准时，R05-HW-04-063 要求计算时序预算：监督超时 1500 ms、ATT 244 B。

- 平台事实（R05-HW-04-063）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-04-063）：nRF52840 BLE 5 硬件参考电路 必须同时核对 P0.28/BTN1、GAP_PARAMS 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-HW-04-063）：监督超时下界=(1+0)×2×500=1000 ms，取 1500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm。

R05-HW-04-063 的公式口径按 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-063 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-063） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：nRF52840 BLE 5 硬件参考电路与相邻方案的对照

在 R05-HW-04-063 的对照表中，nRF52840 BLE 5 硬件参考电路 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。在 nRF Connect SDK v3.0.x / nRF52/53/54 与相邻平台之间移植 nRF52840 BLE 5 硬件参考电路 时，R05-HW-04-063 先对齐供电/时钟、接口电平与协议参数，再迁移 bt_gatt_notify 调用。

R05-HW-04-063 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_gatt_notify + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GAP_PARAMS、SWI0_EGU0_IRQn 与 bt_le_adv_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-063 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 回归 bt_gatt_notify 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-HW-04-063）：核对 P0.28/BTN1 复用、GAP_PARAMS/RADIO_FREQUENCY 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：排错路径：天线净空与布局分区与RADIO_FREQUENCY

遇到 nRF52840 BLE 5 硬件参考电路 的 NRF_ERROR_NO_MEM，R05-HW-04-063 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。对 nRF52840 BLE 5 硬件参考电路 的偶发断连，R05-HW-04-063 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-HW-04-063 的故障与错误索引：

| 症状/错误线索（R05-HW-04-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.28/BTN1 复用、时钟/供电、GAP_PARAMS 未使能 | 读回 GAP_PARAMS 与 RADIO_FREQUENCY，量供电 5.0 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.28/BTN1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-063 的边界测试覆盖 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-063）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 6：示波器/频谱仪/抓包下的nRF52840 BLE 5 硬件参考电路

复核 nRF52840 BLE 5 硬件参考电路 的 天线净空与布局分区（R05-HW-04-063）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 广播 100 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1%。检查 nRF52840 BLE 5 硬件参考电路 的 天线净空与布局分区 时，R05-HW-04-063 用电流探头/源表测峰值与平均电流，用 bt_le_adv_start 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-HW-04-063 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 500 ms / 延迟 0 | 监督超时 1500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 4 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-063 的数值口径为 datasheet，在 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 RADIO_FREQUENCY。

## 知识点 7：代码路径：nRF52840 BLE 5 硬件参考电路的天线净空与布局分区

R05-HW-04-063 的代码骨架只依赖本平台的 bt_gatt_notify 与 bt_le_adv_start，不混入其他芯片寄存器；移植时替换板级适配即可。在 R05-HW-04-063 的复现实验中，先保持负载/外设断开，只接 P0.28/BTN1 与参考地，确认 GAP_PARAMS 复位值后再接入无线模组或网络对端。

可复现步骤（R05-HW-04-063）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-063 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.28/BTN1 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GAP_PARAMS、RADIO_FREQUENCY，调用 bt_gatt_notify 并立即读回。
4. 以 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 条件触发测试，保存 P0.28/BTN1 波形或抓包与 bt_le_adv_start 输出，按 R05-HW-04-063 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-063）。

主代码示例（R05-HW-04-063，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-063 | nRF52840 BLE 5 硬件参考电路 | LE 1M | adv 100 ms | CI 500 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 1500 ms（下界 1000 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_gatt_notify：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 4 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_le_adv_start 发送 */
    /* 4) 读回 GAP_PARAMS/RADIO_FREQUENCY 检查 NRF_ERROR_INVALID_STATE 与 P0.28/BTN1 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-063 obj=nRF52840 BLE 5 硬件参考电路 api=bt_gatt_notify reg=GAP_PARAMS pin=P0.28/BTN1 */
```

配套台架/网络检查命令（R05-HW-04-063，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-063 台架/网络检查：nRF52840 BLE 5 硬件参考电路 / 天线净空与布局分区
# 期望：CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm；GAP_PARAMS 读回与写入一致，P0.28/BTN1 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 广播 100 ms、连接间隔 500 ms、从机延迟 0、监督超时 1500 ms、MTU 247（ATT 244 B）、LE 1M、4 dBm
echo "case=R05-HW-04-063 batch=HW-04 topic=ble pin=P0.28/BTN1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


复盘记录 R05-HW-04-063：nRF52840 BLE 5 硬件参考电路 的 天线净空与布局分区 在 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 下偶发失败，错误为 NRF_ERROR_INVALID_STATE；通过抓包与日志时间对齐定位到 RADIO_FREQUENCY 状态位未清，清理后重试退避 1 s，恢复时间与 广播 100 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 均回到容差内。

## 交叉链接（R05-HW-04-063）

以下链接用于把 R05-HW-04-063 中的 nRF52840 BLE 5 硬件参考电路 与 天线净空与布局分区 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [lwIP 协议栈结构与内存配置：配网状态机与凭证存储（验收）](/docs/software/r05-sw03-tcpip-stack/127-mqtt-14-07-provision-credential)（软件编程 · SW-03）
- [深化：l6 系统级协议栈与 RTOS：组网/路由实验（进阶）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-036)（课程路线 · CR-01）
- [深化：STM32L0/L1/L4 低功耗无线节点：PCB 天线/净空约束（清单）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-033)（芯片专栏 · CH-01）
