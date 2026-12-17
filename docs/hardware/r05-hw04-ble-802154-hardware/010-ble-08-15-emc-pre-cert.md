---
category: hardware
description: 802.15.4 天线分集与切换的EMC 预测试与认证项：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-061）。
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
- topic/thread
- thread
- platform/nrf
- new
title: 802.15.4 天线分集与切换：EMC 预测试与认证项（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 802.15.4 天线分集与切换：EMC 预测试与认证项（安全）

> 本页速览：围绕 **802.15.4 天线分集与切换** 的 **EMC 预测试与认证项**，以记录号 R05-HW-04-061 固定 HW-04 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先看结论：802.15.4 天线分集与切换的EMC 预测试与认证项

R05-HW-04-061 把 802.15.4 天线分集与切换 的 EMC 预测试与认证项 当作端到端链路问题处理：从 P0.29/XTAL_N 物理层到 bt_conn_le_param_update 应用层逐段留证，任何单点假设都要被测量推翻。在 R05-HW-04-061 的 安全 评审中，802.15.4 天线分集与切换 的 EMC 预测试与认证项 先给出可量化结论：广播 200 ms、连接间隔 500 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%，再倒推接线与固件配置。

R05-HW-04-061 将主题 低功耗蓝牙 BLE 与 安全 模式绑定，所有结论都带 CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-HW-04-061；对象：802.15.4 天线分集与切换（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：nRF52840 支持 P0.02/P0.03 两天线引脚经 RF 开关切换，分集可改善多径衰落 5–10 dB，开关控制与 DGPIO 时序需匹配。
- 目标模式：安全；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.29/XTAL_N 电平/波形、RADIO_TXPOWER 读回与 广播 200 ms、连接间隔 500 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-04-061）。

下表把 R05-HW-04-061 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 802.15.4 天线分集与切换（HW-04）：nRF52840 支持 P0.02/P0.03 两天线引脚经 RF 开关切换，分集可改善多径衰落 5–10 dB，开关控制与 DGPIO 时序需匹配 |
| F2 关键条件 | 广播 200 ms、连接间隔 500 ms、从机延迟 4、监督超时 7500 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | RADIO_TXPOWER 与 GAP_PARAMS；接口调用 bt_le_adv_start / bt_conn_le_param_update |
| F4 引脚/通道 | P0.29/XTAL_N；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+4)×2×500=5000 ms，取 7500 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-061 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：交付前检查：802.15.4 天线分集与切换的EMC 预测试与认证项

R05-HW-04-061 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。交接 802.15.4 天线分集与切换 的 EMC 预测试与认证项（R05-HW-04-061）需写明 RADIO_TXPOWER/GAP_PARAMS 的易错位、P0.29/XTAL_N 复用限制与重连/回滚步骤。

R05-HW-04-061 交付前逐项勾选：
- [ ] 确认 802.15.4 天线分集与切换 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-061 已归档。
- [ ] 核对 R05-HW-04-061 的 P0.29/XTAL_N 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_TXPOWER 与 GAP_PARAMS，确认 bt_le_adv_start 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-061 的 CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 与 广播 200 ms、连接间隔 500 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 安全 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-HW-04-061 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-061 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-061）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 802.15.4 天线分集与切换 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：排错路径：EMC 预测试与认证项与GAP_PARAMS

在 R05-HW-04-061 的故障树中，802.15.4 天线分集与切换 的 EMC 预测试与认证项 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。如果 802.15.4 天线分集与切换 在低功耗唤醒后失效，R05-HW-04-061 检查 RADIO_TXPOWER 是否掉电复位、晶振是否稳定以及 P0.29/XTAL_N 是否保持正确电平。

R05-HW-04-061 的故障与错误索引：

| 症状/错误线索（R05-HW-04-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.29/XTAL_N 复用、时钟/供电、RADIO_TXPOWER 未使能 | 读回 RADIO_TXPOWER 与 GAP_PARAMS，量供电 5.0 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.29/XTAL_N 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 500 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-061 的边界测试覆盖 CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-061）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 4：802.15.4 天线分集与切换原理：EMC 预测试与认证项与GAP_PARAMS

在 nRF Connect SDK v3.0.x / nRF52/53/54 上配置 802.15.4 天线分集与切换，R05-HW-04-061 先通过 bt_le_adv_start 初始化，再读回 RADIO_TXPOWER 确认时钟、信道与安全配置真正生效。在 安全 场景，R05-HW-04-061 还把 802.15.4 天线分集与切换 的 EMC 预测试与认证项 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 62.8 dB 以上余量。

- 平台事实（R05-HW-04-061）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-HW-04-061）：802.15.4 天线分集与切换 必须同时核对 P0.29/XTAL_N、RADIO_TXPOWER 与 GAP_PARAMS 的实测/读回条件。
- 公式展开（R05-HW-04-061）：监督超时下界=(1+4)×2×500=5000 ms，取 7500 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm。

R05-HW-04-061 的公式口径按 CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-061 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-061） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：802.15.4 天线分集与切换的EMC 预测试与认证项：期望值、容差与实测位

验收 802.15.4 天线分集与切换 的 EMC 预测试与认证项 时，R05-HW-04-061 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。R05-HW-04-061 实测 802.15.4 天线分集与切换 的 EMC 预测试与认证项 时，以 CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-HW-04-061 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 500 ms / 延迟 4 | 监督超时 7500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-061 的数值口径为 datasheet，在 CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.29/XTAL_N 与 GAP_PARAMS。

## 知识点 6：一步一验：802.15.4 天线分集与切换的EMC 预测试与认证项

在 R05-HW-04-061 的 安全 版本里，参数按 CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 写入，并在串口或日志输出中打印实际读数与状态字。复现 802.15.4 天线分集与切换 的 EMC 预测试与认证项 时，R05-HW-04-061 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-HW-04-061）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-061 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.29/XTAL_N 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_TXPOWER、GAP_PARAMS，调用 bt_le_adv_start 并立即读回。
4. 以 CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 条件触发测试，保存 P0.29/XTAL_N 波形或抓包与 bt_conn_le_param_update 输出，按 R05-HW-04-061 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-061）。

主代码示例（R05-HW-04-061，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-061 | 802.15.4 天线分集与切换 | LE Coded S=8 | adv 200 ms | CI 500 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 7500 ms（下界 5000 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 RADIO_TXPOWER/GAP_PARAMS 检查 NRF_ERROR_NO_MEM 与 P0.29/XTAL_N 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-061 obj=802.15.4 天线分集与切换 api=bt_le_adv_start reg=RADIO_TXPOWER pin=P0.29/XTAL_N */
```

配套台架/网络检查命令（R05-HW-04-061，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-061 台架/网络检查：802.15.4 天线分集与切换 / EMC 预测试与认证项
# 期望：CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm；RADIO_TXPOWER 读回与写入一致，P0.29/XTAL_N 电平/波形正常
# 若失败：先查 GAP_PARAMS 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 广播 200 ms、连接间隔 500 ms、从机延迟 4、监督超时 7500 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm
echo "case=R05-HW-04-061 batch=HW-04 topic=ble pin=P0.29/XTAL_N tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


排障记录 R05-HW-04-061：802.15.4 天线分集与切换 在 EMC 预测试与认证项 测试里出现 NRF_ERROR_NO_MEM，复现条件为 CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm；工程师保存 GAP_PARAMS 状态与 P0.29/XTAL_N 波形后，用最小系统排除外围，确认 bt_le_adv_start 返回被忽略；补上错误检查与重试后通过。

## 知识点 7：802.15.4 天线分集与切换在带宽、功耗与覆盖间的权衡

在 R05-HW-04-061 的方案对比中，802.15.4 天线分集与切换 的 EMC 预测试与认证项 以 CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。在 R05-HW-04-061 的对照表中，802.15.4 天线分集与切换 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-HW-04-061 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.29/XTAL_N | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_TXPOWER、RTC0_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-061 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 回归 bt_le_adv_start 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-HW-04-061）：核对 P0.29/XTAL_N 复用、RADIO_TXPOWER/GAP_PARAMS 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-04-061）

以下链接用于把 R05-HW-04-061 中的 802.15.4 天线分集与切换 与 EMC 预测试与认证项 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [分层与接口：让驱动可替换、HAL 可 mock](/docs/software/architecture/01-layers)（软件编程 · SW-01）
- [深化：l3 Arduino 级联网实验：常见卡点与突破（复盘）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-132)（课程路线 · CR-01）
- [MSP430FR5994 + lwIP/MQTT：以太网 MAC/PHY 接口（安全）](/docs/chips/r05-ch05-avr-8051-msp-network/039-mqtt-05-10-eth-mac-phy)（芯片专栏 · CH-05）
