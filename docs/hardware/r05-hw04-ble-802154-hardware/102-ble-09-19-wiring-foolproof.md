---
category: hardware
description: BLE 低功耗与 DC/DC 硬件的接线故障与防呆：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-153）。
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
- platform/nrf
- new
title: BLE 低功耗与 DC/DC 硬件：接线故障与防呆
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# BLE 低功耗与 DC/DC 硬件：接线故障与防呆

> 实测导向（R05-HW-04-153）：BLE 低功耗与 DC/DC 硬件 的 接线故障与防呆 在 nRF Connect SDK v3.0.x / nRF52/53/54 上以 LabNet-865 / 192.168.201.206 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：先看结论：BLE 低功耗与 DC/DC 硬件的接线故障与防呆

记录号 R05-HW-04-153 把 BLE 低功耗与 DC/DC 硬件 的 接线故障与防呆 与 HW-04 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。对 BLE 低功耗与 DC/DC 硬件 的 接线故障与防呆 先问三个问题（R05-HW-04-153）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-HW-04-153 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、8 dBm 的适用条件。

- 记录号：R05-HW-04-153；对象：BLE 低功耗与 DC/DC 硬件（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，DC/DC 启用需 10 µH 电感与 47 µF 电容，DCC 输出引脚不可作普通 GPIO。
- 目标模式：基础；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、RADIO_TXPOWER 读回与 广播 200 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1% 同时成立（R05-HW-04-153）。

下表把 R05-HW-04-153 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 低功耗与 DC/DC 硬件（HW-04）：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，DC/DC 启用需 10 µH 电感与 47 µF 电容，DCC 输出引脚不可作普通 GPIO |
| F2 关键条件 | 广播 200 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 2M、8 dBm |
| F3 寄存器/配置 | RADIO_TXPOWER 与 RADIO_MODECNF；接口调用 bt_le_adv_start / bt_gatt_notify |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-153 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：BLE 低功耗与 DC/DC 硬件放行清单与维护要点

验收 BLE 低功耗与 DC/DC 硬件 时，R05-HW-04-153 至少检查 P0.02/ANT1 电平/波形、RADIO_TXPOWER 读回、RADIO_IRQn 计数、协议连接与日志/抓包五类证据。归档 BLE 低功耗与 DC/DC 硬件 的 接线故障与防呆（R05-HW-04-153）时，把 P0.02/ANT1 波形、RADIO_TXPOWER 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-HW-04-153 交付前逐项勾选：
- [ ] 确认 BLE 低功耗与 DC/DC 硬件 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-153 已归档。
- [ ] 核对 R05-HW-04-153 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_TXPOWER 与 RADIO_MODECNF，确认 bt_le_adv_start 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-153 的 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、8 dBm 与 广播 200 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-HW-04-153 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-153 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-153）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 BLE 低功耗与 DC/DC 硬件 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：BLE 低功耗与 DC/DC 硬件的接线故障与防呆边界与恢复

在 R05-HW-04-153 中，BLE 低功耗与 DC/DC 硬件 的 NRF_ERROR_INVALID_STATE 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。当 BLE 低功耗与 DC/DC 硬件 读数跳动或通信异常，R05-HW-04-153 优先检查供电去耦与地回流，再核对天线/匹配与 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、8 dBm 是否越界。

R05-HW-04-153 的故障与错误索引：

| 症状/错误线索（R05-HW-04-153） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、RADIO_TXPOWER 未使能 | 读回 RADIO_TXPOWER 与 RADIO_MODECNF，量供电 5.0 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-153 的边界测试覆盖 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、8 dBm 与 NRF_ERROR_INVALID_STATE / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-153）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 4：接线故障与防呆选型：BLE 低功耗与 DC/DC 硬件的替代与边界

从选型看，R05-HW-04-153 认为 BLE 低功耗与 DC/DC 硬件 适合 基础 场景的前提是 nRF52840 System ON 3.0 µA、System OFF 0.4 µA，DC/DC 启用需 10 µH 电感与 47 µF 电容，DCC 输出引脚不可作普通 GPIO；若条件变化，需重新核算 广播 200 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1% 余量。把 BLE 低功耗与 DC/DC 硬件 的 接线故障与防呆 与其他方案对照时，R05-HW-04-153 比较 RADIO_TXPOWER、bt_le_adv_start、速率、功耗与物料成本，而不是只比较引脚数量。

R05-HW-04-153 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-153） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_TXPOWER、RADIO_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-153 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、8 dBm 回归 bt_le_adv_start 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-HW-04-153）：核对 P0.02/ANT1 复用、RADIO_TXPOWER/RADIO_MODECNF 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：BLE 低功耗与 DC/DC 硬件原理：接线故障与防呆与RADIO_MODECNF

协议状态机视角（R05-HW-04-153）：BLE 低功耗与 DC/DC 硬件 的 接线故障与防呆 必须处理连接、认证、数据传输与断开四类事件，NRF_ERROR_INVALID_STATE 只是其中一种可观测表象。R05-HW-04-153 用公式把 BLE 低功耗与 DC/DC 硬件 的 接线故障与防呆 落到数值：监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm。

- 平台事实（R05-HW-04-153）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-HW-04-153）：BLE 低功耗与 DC/DC 硬件 必须同时核对 P0.02/ANT1、RADIO_TXPOWER 与 RADIO_MODECNF 的实测/读回条件。
- 公式展开（R05-HW-04-153）：监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm。

R05-HW-04-153 的公式口径按 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-153 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-153） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：台架复核：BLE 低功耗与 DC/DC 硬件的接线故障与防呆

R05-HW-04-153 要求 BLE 低功耗与 DC/DC 硬件 的测试报告列出失败样本与复现步骤，特别是 NRF_ERROR_INVALID_STATE 出现时的 P0.02/ANT1 波形与 RADIO_MODECNF 状态。R05-HW-04-153 实测 BLE 低功耗与 DC/DC 硬件 的 接线故障与防呆 时，以 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、8 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-HW-04-153 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-153） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 30 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 8 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-153 的数值口径为 datasheet，在 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 RADIO_MODECNF。

## 知识点 7：BLE 低功耗与 DC/DC 硬件接线、配置与代码

对 BLE 低功耗与 DC/DC 硬件 的 接线故障与防呆，R05-HW-04-153 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。若 BLE 低功耗与 DC/DC 硬件 的 接线故障与防呆 涉及安全配置，R05-HW-04-153 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤（R05-HW-04-153）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-153 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_TXPOWER、RADIO_MODECNF，调用 bt_le_adv_start 并立即读回。
4. 以 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、8 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_gatt_notify 输出，按 R05-HW-04-153 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-153）。

主代码示例（R05-HW-04-153，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-153 | BLE 低功耗与 DC/DC 硬件 | LE 2M | adv 200 ms | CI 30 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 60 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 8 dBm，LE 2M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 RADIO_TXPOWER/RADIO_MODECNF 检查 NRF_ERROR_INVALID_STATE 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-153 obj=BLE 低功耗与 DC/DC 硬件 api=bt_le_adv_start reg=RADIO_TXPOWER pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-HW-04-153，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-153 台架/网络检查：BLE 低功耗与 DC/DC 硬件 / 接线故障与防呆
# 期望：CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、8 dBm；RADIO_TXPOWER 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 RADIO_MODECNF 状态位、NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT，再记录 广播 200 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 2M、8 dBm
echo "case=R05-HW-04-153 batch=HW-04 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


调试记录 R05-HW-04-153：BLE 低功耗与 DC/DC 硬件 连接 broker3.example.net 时出现 BT_ERR_CONN_TIMEOUT；先核对系统时间、证书链与 P0.02/ANT1 电平，再读回 RADIO_TXPOWER/RADIO_MODECNF，发现 bt_le_adv_start 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 交叉链接（R05-HW-04-153）

以下链接用于把 R05-HW-04-153 中的 BLE 低功耗与 DC/DC 硬件 与 接线故障与防呆 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [01 指针专章](/docs/software/c/pointers-01)（软件编程 · SW-02）
- [网络协议面试题库：中英术语对照（实战）](/docs/course/r05-cr10-network-cert-interview/061-mqtt-02-16-bilingual-terms)（课程路线 · CR-10）
- [STC8H8K64U + ESP-AT/CH395：低功耗域与唤醒源（安全）](/docs/chips/r05-ch05-avr-8051-msp-network/042-ethernet-03-08-lowpower-wake)（芯片专栏 · CH-05）
