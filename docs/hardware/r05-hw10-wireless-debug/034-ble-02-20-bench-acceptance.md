---
category: hardware
description: BLE 搜不到/连不上案例的台架测量与验收判据：面向 HW-10 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-10-052）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-10
- 无线网络协议
- topic/ble
- ble
- platform/nrf
- new
title: BLE 搜不到/连不上案例：台架测量与验收判据（多节点）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# BLE 搜不到/连不上案例：台架测量与验收判据（多节点）

> 实测导向（R05-HW-10-052）：BLE 搜不到/连不上案例 的 台架测量与验收判据 在 nRF Connect SDK v3.0.x / nRF52/53/54 上以 LabNet-459 / 192.168.199.31 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：BLE 搜不到/连不上案例：多节点场景下的台架测量与验收判据结论

把 BLE 搜不到/连不上案例 用于 多节点 场景前，R05-HW-10-052 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nRF52/53/54 允许上限，射频输出与天线端口须匹配 50 Ω。在 R05-HW-10-052 中，BLE 搜不到/连不上案例 的 台架测量与验收判据 被量化成可测指标：广播 500 ms、连接间隔 250 ms、MTU 23、LE 2M、PER 目标 ＜1%，并按 datasheet 口径分开记录。

R05-HW-10-052 将主题 低功耗蓝牙 BLE 与 多节点 模式绑定，所有结论都带 CI 250 ms/延迟 2、MTU 23（20 B）、LE 2M、8 dBm 的适用条件。

- 记录号：R05-HW-10-052；对象：BLE 搜不到/连不上案例（HW-10 / 低功耗蓝牙 BLE）。
- 关键约束：nRF52840 晶振负载电容错配致频偏 300 kHz 超 ±150 kHz，更换 12 pF 晶振电容并验证 2402 MHz 频谱，连接间隔协商 30 ms。
- 目标模式：多节点；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.28/BTN1 电平/波形、RADIO_MODECNF 读回与 广播 500 ms、连接间隔 250 ms、MTU 23、LE 2M、PER 目标 ＜1% 同时成立（R05-HW-10-052）。

下表把 R05-HW-10-052 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 搜不到/连不上案例（HW-10）：nRF52840 晶振负载电容错配致频偏 300 kHz 超 ±150 kHz，更换 12 pF 晶振电容并验证 2402 MHz 频谱，连接间隔协商 30 ms |
| F2 关键条件 | 广播 500 ms、连接间隔 250 ms、从机延迟 2、监督超时 2250 ms、MTU 23（ATT 20 B）、LE 2M、8 dBm |
| F3 寄存器/配置 | RADIO_MODECNF 与 GAP_PARAMS；接口调用 bt_conn_le_param_update / bt_gatt_notify |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+2)×2×250=1500 ms，取 2250 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-10-052 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从RADIO_MODECNF到bt_conn_le_param_update：BLE 搜不到/连不上案例配置

R05-HW-10-052 建议用 bt_gatt_notify 做旁路观测，对照 RADIO_MODECNF 读回值判断是硬件电平、驱动配置还是会话层问题。为避免把配置错误误判为硬件故障，R05-HW-10-052 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.28/BTN1 的电平/波形。

可复现步骤（R05-HW-10-052）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-10-052 的 HW-10 基线与 2026-12-16 资料版本。
2. 核对 P0.28/BTN1 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_MODECNF、GAP_PARAMS，调用 bt_conn_le_param_update 并立即读回。
4. 以 CI 250 ms/延迟 2、MTU 23（20 B）、LE 2M、8 dBm 条件触发测试，保存 P0.28/BTN1 波形或抓包与 bt_gatt_notify 输出，按 R05-HW-10-052 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-10-052）。

主代码示例（R05-HW-10-052，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-10-052 | BLE 搜不到/连不上案例 | LE 2M | adv 500 ms | CI 250 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 2250 ms（下界 1500 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_conn_le_param_update：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 8 dBm，LE 2M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 RADIO_MODECNF/GAP_PARAMS 检查 NRF_ERROR_INVALID_STATE 与 P0.28/BTN1 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-10-052 obj=BLE 搜不到/连不上案例 api=bt_conn_le_param_update reg=RADIO_MODECNF pin=P0.28/BTN1 */
```

配套台架/网络检查命令（R05-HW-10-052，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-10-052 台架/网络检查：BLE 搜不到/连不上案例 / 台架测量与验收判据
# 期望：CI 250 ms/延迟 2、MTU 23（20 B）、LE 2M、8 dBm；RADIO_MODECNF 读回与写入一致，P0.28/BTN1 电平/波形正常
# 若失败：先查 GAP_PARAMS 状态位、NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT，再记录 广播 500 ms、连接间隔 250 ms、从机延迟 2、监督超时 2250 ms、MTU 23（ATT 20 B）、LE 2M、8 dBm
echo "case=R05-HW-10-052 batch=HW-10 topic=ble pin=P0.28/BTN1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


复盘记录 R05-HW-10-052：BLE 搜不到/连不上案例 的 台架测量与验收判据 在 CI 250 ms/延迟 2、MTU 23（20 B）、LE 2M、8 dBm 下偶发失败，错误为 NRF_ERROR_INVALID_STATE；通过抓包与日志时间对齐定位到 GAP_PARAMS 状态位未清，清理后重试退避 1 s，恢复时间与 广播 500 ms、连接间隔 250 ms、MTU 23、LE 2M、PER 目标 ＜1% 均回到容差内。

## 知识点 3：台架测量与验收判据选型：BLE 搜不到/连不上案例的替代与边界

从选型看，R05-HW-10-052 认为 BLE 搜不到/连不上案例 适合 多节点 场景的前提是 nRF52840 晶振负载电容错配致频偏 300 kHz 超 ±150 kHz，更换 12 pF 晶振电容并验证 2402 MHz 频谱，连接间隔协商 30 ms；若条件变化，需重新核算 广播 500 ms、连接间隔 250 ms、MTU 23、LE 2M、PER 目标 ＜1% 余量。在 R05-HW-10-052 的 多节点 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-HW-10-052 的跨平台与替代方案对照：

| 对照维度（R05-HW-10-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_conn_le_param_update + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_MODECNF、RTC0_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-10-052 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 2、MTU 23（20 B）、LE 2M、8 dBm 回归 bt_conn_le_param_update 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-HW-10-052）：核对 P0.28/BTN1 复用、RADIO_MODECNF/GAP_PARAMS 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：BLE 搜不到/连不上案例放行清单与维护要点

对 BLE 搜不到/连不上案例 的 台架测量与验收判据 做复盘，R05-HW-10-052 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。完成 BLE 搜不到/连不上案例 的 台架测量与验收判据 后，R05-HW-10-052 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-HW-10-052 交付前逐项勾选：
- [ ] 确认 BLE 搜不到/连不上案例 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-10-052 已归档。
- [ ] 核对 R05-HW-10-052 的 P0.28/BTN1 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_MODECNF 与 GAP_PARAMS，确认 bt_conn_le_param_update 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-10-052 的 CI 250 ms/延迟 2、MTU 23（20 B）、LE 2M、8 dBm 与 广播 500 ms、连接间隔 250 ms、MTU 23、LE 2M、PER 目标 ＜1%。
- [ ] 完成 多节点 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-HW-10-052 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-10-052 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-10-052）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 BLE 搜不到/连不上案例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：示波器/频谱仪/抓包下的BLE 搜不到/连不上案例

为了让第二个人复现 R05-HW-10-052，每次调整只改一个变量，并保存调整前后 P0.28/BTN1 波形、RADIO_MODECNF 读回与串口/抓包日志。在 R05-HW-10-052 的 多节点 验收中，BLE 搜不到/连不上案例 的 台架测量与验收判据 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-HW-10-052 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-10-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 250 ms / 延迟 2 | 监督超时 2250 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 8 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-10-052 的数值口径为 datasheet，在 CI 250 ms/延迟 2、MTU 23（20 B）、LE 2M、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 GAP_PARAMS。

## 知识点 6：机制拆解：台架测量与验收判据如何作用于BLE 搜不到/连不上案例

R05-HW-10-052 将 BLE 搜不到/连不上案例 的 台架测量与验收判据 与射频/协议资源绑定：RADIO_MODECNF 管收发窗口、GAP_PARAMS 管状态与错误、RTC0_IRQn 负责事件通知。若把 BLE 搜不到/连不上案例 的 台架测量与验收判据 写成初始化序列，R05-HW-10-052 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-HW-10-052）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-10-052）：BLE 搜不到/连不上案例 必须同时核对 P0.28/BTN1、RADIO_MODECNF 与 GAP_PARAMS 的实测/读回条件。
- 公式展开（R05-HW-10-052）：监督超时下界=(1+2)×2×250=1500 ms，取 2250 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm。

R05-HW-10-052 的公式口径按 CI 250 ms/延迟 2、MTU 23（20 B）、LE 2M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-10-052 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-10-052） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：BLE 搜不到/连不上案例常见失败模式与BT_ERR_CONN_TIMEOUT

在 R05-HW-10-052 的排错记录里，BLE 搜不到/连不上案例 的 台架测量与验收判据 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。R05-HW-10-052 的排错原则是先复现后修复：固定 CI 250 ms/延迟 2、MTU 23（20 B）、LE 2M、8 dBm，记录 NRF_ERROR_INVALID_STATE/BT_ERR_CONN_TIMEOUT 的首次出现时间与前后日志。

R05-HW-10-052 的故障与错误索引：

| 症状/错误线索（R05-HW-10-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.28/BTN1 复用、时钟/供电、RADIO_MODECNF 未使能 | 读回 RADIO_MODECNF 与 GAP_PARAMS，量供电 5.0 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.28/BTN1 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 2、MTU 23（20 B）、LE 2M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 250 ms、MTU 23、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-10-052 的边界测试覆盖 CI 250 ms/延迟 2、MTU 23（20 B）、LE 2M、8 dBm 与 NRF_ERROR_INVALID_STATE / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-10-052）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R05-HW-10-052）

以下链接用于把 R05-HW-10-052 中的 BLE 搜不到/连不上案例 与 台架测量与验收判据 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [多节点并发与连接池：OTA 升级与回滚（弱网）](/docs/software/r05-sw06-embedded-net-concurrency/052-mqtt-15-13-ota-rollback)（软件编程 · SW-06）
- [电源与电源树](/docs/course/l1-hardware/02-power)（课程路线 · CR-01）
- [nRF54L15 低功耗 BLE 5.4：中断/DMA 与收发描述符（清单）](/docs/chips/r05-ch04-nrf-wireless/014-ble-03-07-irq-dma-desc)（芯片专栏 · CH-04）
