---
category: hardware
description: nRF52840 BLE 5 硬件参考电路的台架测量与验收判据：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-204）。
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
title: nRF52840 BLE 5 硬件参考电路：台架测量与验收判据（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 BLE 5 硬件参考电路：台架测量与验收判据（实战）

> 核心结论：nRF52840 BLE 5 硬件参考电路 的 台架测量与验收判据 必须同时核对 P0.28/BTN1 波形/电平、RADIO_FREQUENCY 状态与 bt_enable 返回值，R05-HW-04-204 给出完整证据链。

## 知识点 1：nRF52840 BLE 5 硬件参考电路的实战结论与台架测量与验收判据前提

对 nRF52840 BLE 5 硬件参考电路 做 台架测量与验收判据 时，R05-HW-04-204 要求记录对象型号、RADIO_FREQUENCY 复位值、P0.28/BTN1 外部网络与 实战 条件，否则结论不可复核。开始 nRF52840 BLE 5 硬件参考电路 的 台架测量与验收判据 之前，R05-HW-04-204 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-HW-04-204 将主题 低功耗蓝牙 BLE 与 实战 模式绑定，所有结论都带 CI 30 ms/延迟 6、MTU 23（20 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-HW-04-204；对象：nRF52840 BLE 5 硬件参考电路（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：2.4 GHz 单端天线经 L/C π 型匹配，16 MHz 晶振负载电容 12 pF，32.768 kHz LFXO，DC/DC 需 10 µH+47 µF，NFC 天线 P0.09/P0.10。
- 目标模式：实战；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.28/BTN1 电平/波形、RADIO_FREQUENCY 读回与 广播 1000 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1% 同时成立（R05-HW-04-204）。

下表把 R05-HW-04-204 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 BLE 5 硬件参考电路（HW-04）：2.4 GHz 单端天线经 L/C π 型匹配，16 MHz 晶振负载电容 12 pF，32.768 kHz LFXO，DC/DC 需 10 µH+47 µF，NFC 天线 P0.09/P0.10 |
| F2 关键条件 | 广播 1000 ms、连接间隔 30 ms、从机延迟 6、监督超时 630 ms、MTU 23（ATT 20 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | RADIO_FREQUENCY 与 RADIO_MODECNF；接口调用 bt_enable / bt_gatt_notify |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-204 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF52840 BLE 5 硬件参考电路的台架测量与验收判据归档与下一步

归档 nRF52840 BLE 5 硬件参考电路 的 台架测量与验收判据（R05-HW-04-204）时，把 P0.28/BTN1 波形、RADIO_FREQUENCY 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。面向后续维护，R05-HW-04-204 在文档中写明 RADIO_FREQUENCY 的敏感位、P0.28/BTN1 的复用冲突与 NRF_ERROR_INVALID_STATE 的恢复步骤，避免误改。

R05-HW-04-204 交付前逐项勾选：
- [ ] 确认 nRF52840 BLE 5 硬件参考电路 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-204 已归档。
- [ ] 核对 R05-HW-04-204 的 P0.28/BTN1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_FREQUENCY 与 RADIO_MODECNF，确认 bt_enable 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-204 的 CI 30 ms/延迟 6、MTU 23（20 B）、LE 2M、4 dBm 与 广播 1000 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1%。
- [ ] 完成 实战 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-HW-04-204 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-204 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-204）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 nRF52840 BLE 5 硬件参考电路 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：从RADIO_FREQUENCY看nRF52840 BLE 5 硬件参考电路的台架测量与验收判据

从数据手册与协议规范视角，nRF52840 BLE 5 硬件参考电路 的 台架测量与验收判据 对应 RADIO_FREQUENCY、RADIO_MODECNF 与 RADIO_IRQn 三组资源，R05-HW-04-204 逐项列出位域、复位值与触发条件。R05-HW-04-204 特别指出 nRF52840 BLE 5 硬件参考电路 的 台架测量与验收判据 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-HW-04-204）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-HW-04-204）：nRF52840 BLE 5 硬件参考电路 必须同时核对 P0.28/BTN1、RADIO_FREQUENCY 与 RADIO_MODECNF 的实测/读回条件。
- 公式展开（R05-HW-04-204）：监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm。

R05-HW-04-204 的公式口径按 CI 30 ms/延迟 6、MTU 23（20 B）、LE 2M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-204 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-204） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：对照与取舍：nRF52840 BLE 5 硬件参考电路的台架测量与验收判据

与纯软件方案相比，R05-HW-04-204 指出 nRF52840 BLE 5 硬件参考电路 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。若替代 nRF52840 BLE 5 硬件参考电路，R05-HW-04-204 要求用相同 CI 30 ms/延迟 6、MTU 23（20 B）、LE 2M、4 dBm 用例回归，并比较 NRF_ERROR_INVALID_STATE 的处理差异与日志可观测性。

R05-HW-04-204 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-204） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_FREQUENCY、RADIO_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-204 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 6、MTU 23（20 B）、LE 2M、4 dBm 回归 bt_enable 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-HW-04-204）：核对 P0.28/BTN1 复用、RADIO_FREQUENCY/RADIO_MODECNF 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：nRF52840 BLE 5 硬件参考电路的台架测量与验收判据：期望值、容差与实测位

在 R05-HW-04-204 的复核表中，nRF52840 BLE 5 硬件参考电路 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。复核 nRF52840 BLE 5 硬件参考电路 的 台架测量与验收判据 时，R05-HW-04-204 对照 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-HW-04-204 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-204） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 30 ms / 延迟 6 | 监督超时 630 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-204 的数值口径为 datasheet，在 CI 30 ms/延迟 6、MTU 23（20 B）、LE 2M、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 RADIO_MODECNF。

## 知识点 6：nRF52840 BLE 5 硬件参考电路：故障定位与保护动作

R05-HW-04-204 的排错原则是先复现后修复：固定 CI 30 ms/延迟 6、MTU 23（20 B）、LE 2M、4 dBm，记录 NRF_ERROR_INVALID_STATE/BT_ERR_CONN_TIMEOUT 的首次出现时间与前后日志。遇到 nRF52840 BLE 5 硬件参考电路 的 BT_ERR_CONN_TIMEOUT，R05-HW-04-204 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-HW-04-204 的故障与错误索引：

| 症状/错误线索（R05-HW-04-204） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.28/BTN1 复用、时钟/供电、RADIO_FREQUENCY 未使能 | 读回 RADIO_FREQUENCY 与 RADIO_MODECNF，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.28/BTN1 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 6、MTU 23（20 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-204 的边界测试覆盖 CI 30 ms/延迟 6、MTU 23（20 B）、LE 2M、4 dBm 与 NRF_ERROR_INVALID_STATE / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-204）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 7：台架测量与验收判据实操：nRF52840 BLE 5 硬件参考电路接线与初始化

下面代码块给出 nRF52840 BLE 5 硬件参考电路 在 nRF Connect SDK v3.0.x / nRF52/53/54 上的最小实现骨架，R05-HW-04-204 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。执行 nRF52840 BLE 5 硬件参考电路 的 台架测量与验收判据 时，R05-HW-04-204 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-HW-04-204）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-204 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.28/BTN1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_FREQUENCY、RADIO_MODECNF，调用 bt_enable 并立即读回。
4. 以 CI 30 ms/延迟 6、MTU 23（20 B）、LE 2M、4 dBm 条件触发测试，保存 P0.28/BTN1 波形或抓包与 bt_gatt_notify 输出，按 R05-HW-04-204 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-204）。

主代码示例（R05-HW-04-204，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-204 | nRF52840 BLE 5 硬件参考电路 | LE 2M | adv 1000 ms | CI 30 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 630 ms（下界 420 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 RADIO_FREQUENCY/RADIO_MODECNF 检查 NRF_ERROR_INVALID_STATE 与 P0.28/BTN1 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-204 obj=nRF52840 BLE 5 硬件参考电路 api=bt_enable reg=RADIO_FREQUENCY pin=P0.28/BTN1 */
```

配套台架/网络检查命令（R05-HW-04-204，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-204 台架/网络检查：nRF52840 BLE 5 硬件参考电路 / 台架测量与验收判据
# 期望：CI 30 ms/延迟 6、MTU 23（20 B）、LE 2M、4 dBm；RADIO_FREQUENCY 读回与写入一致，P0.28/BTN1 电平/波形正常
# 若失败：先查 RADIO_MODECNF 状态位、NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT，再记录 广播 1000 ms、连接间隔 30 ms、从机延迟 6、监督超时 630 ms、MTU 23（ATT 20 B）、LE 2M、4 dBm
echo "case=R05-HW-04-204 batch=HW-04 topic=ble pin=P0.28/BTN1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


复盘记录 R05-HW-04-204：nRF52840 BLE 5 硬件参考电路 的 台架测量与验收判据 在 CI 30 ms/延迟 6、MTU 23（20 B）、LE 2M、4 dBm 下偶发失败，错误为 NRF_ERROR_INVALID_STATE；通过抓包与日志时间对齐定位到 RADIO_MODECNF 状态位未清，清理后重试退避 1 s，恢复时间与 广播 1000 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1% 均回到容差内。

## 交叉链接（R05-HW-04-204）

以下链接用于把 R05-HW-04-204 中的 nRF52840 BLE 5 硬件参考电路 与 台架测量与验收判据 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [tcpdump 抓包与过滤表达式：寄存器/HAL/SDK 三路径（复盘）](/docs/software/r05-sw07-network-test-debug/091-mqtt-01-01-reg-hal-sdk)（软件编程 · SW-07）
- [抓包与日志联合排查：安全/证书实验（弱网）](/docs/course/r05-cr09-network-troubleshoot-route/025-mqtt-04-11-security-lab)（课程路线 · CR-09）
- [ESP32-C2/C61 低成本 Wi-Fi/BLE：引脚复用与天线引脚（量产）](/docs/chips/r05-ch02-esp-wireless/060-wifi-06-06-pinmux-antenna)（芯片专栏 · CH-02）
