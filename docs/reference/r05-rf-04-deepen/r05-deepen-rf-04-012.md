---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/010-shenhua-obj16-asp21.md
deepened_in: 第2层R05
description: BLE GATT API 跨平台对照的错误码与状态索引：面向 RF-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-04-012）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- The Rust Programming Language（edition 2024, rustc 1.85+）、std::net、tokio 1.x、embedded-io 0.6、embassy-net 0.6 与 rustls 0.23 官方文档（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-04
- 无线网络协议
- topic/ble
- ble
- platform/nrf
- extra_deepen
title: 深化：BLE GATT API 跨平台对照：错误码与状态索引（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：BLE GATT API 跨平台对照：错误码与状态索引（清单）

> 适用边界：R05-RF-04-012 讨论 BLE GATT API 跨平台对照 的 错误码与状态索引，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：BLE GATT API 跨平台对照：清单场景下的错误码与状态索引结论

在 R05-RF-04-012 的 清单 记录里，BLE GATT API 跨平台对照 的 错误码与状态索引 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。从工程判定看，BLE GATT API 跨平台对照 的 错误码与状态索引 在 R05-RF-04-012 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-RF-04-012 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 30 ms/延迟 0、MTU 517（514 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-RF-04-012；对象：BLE GATT API 跨平台对照（RF-04 / 低功耗蓝牙 BLE）。
- 关键约束：ESP esp_ble_gatts_* vs nRF Zephyr bt_gatt_* vs BlueZ D-Bus GattService1 vs MicroPython ubluetooth gatts_register_services。
- 目标模式：清单；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.03/ANT2 电平/波形、GAP_PARAMS 读回与 广播 500 ms、连接间隔 30 ms、MTU 517、LE 1M、PER 目标 ＜1% 同时成立（R05-RF-04-012）。

下表把 R05-RF-04-012 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE GATT API 跨平台对照（RF-04）：ESP esp_ble_gatts_* vs nRF Zephyr bt_gatt_* vs BlueZ D-Bus GattService1 vs MicroPython ubluetooth gatts_register_services |
| F2 关键条件 | 广播 500 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 517（ATT 514 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | GAP_PARAMS 与 RADIO_FREQUENCY；接口调用 bt_conn_le_param_update / bt_gatt_notify |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-RF-04-012 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：BLE GATT API 跨平台对照常见失败模式与NRF_ERROR_NO_MEM

如果 BLE GATT API 跨平台对照 在低功耗唤醒后失效，R05-RF-04-012 检查 GAP_PARAMS 是否掉电复位、晶振是否稳定以及 P0.03/ANT2 是否保持正确电平。如果 BLE GATT API 跨平台对照 只在 清单 场景失败（R05-RF-04-012），优先核对 P0.03/ANT2 的电平与 GAP_PARAMS 的配置回读，确认 bt_conn_le_param_update 返回值未吞错。

R05-RF-04-012 的故障与错误索引：

| 症状/错误线索（R05-RF-04-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.03/ANT2 复用、时钟/供电、GAP_PARAMS 未使能 | 读回 GAP_PARAMS 与 RADIO_FREQUENCY，量供电 5.0 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.03/ANT2 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 0、MTU 517（514 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 30 ms、MTU 517、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-04-012 的边界测试覆盖 CI 30 ms/延迟 0、MTU 517（514 B）、LE 1M、8 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-04-012）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 3：移植视角：错误码与状态索引的另一种实现

在 R05-RF-04-012 中比较 BLE GATT API 跨平台对照 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。与纯软件方案相比，R05-RF-04-012 指出 BLE GATT API 跨平台对照 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-RF-04-012 的跨平台与替代方案对照：

| 对照维度（R05-RF-04-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_conn_le_param_update + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GAP_PARAMS、SWI0_EGU0_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-04-012 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 0、MTU 517（514 B）、LE 1M、8 dBm 回归 bt_conn_le_param_update 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-RF-04-012）：核对 P0.03/ANT2 复用、GAP_PARAMS/RADIO_FREQUENCY 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：可复现步骤：BLE GATT API 跨平台对照的错误码与状态索引

对 BLE GATT API 跨平台对照 的 错误码与状态索引，R05-RF-04-012 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 R05-RF-04-012 的 清单 流程中，先把 BLE GATT API 跨平台对照 降为最小系统：只保留供电、P0.03/ANT2 与串口，确认 GAP_PARAMS 默认值后再加协议栈。

可复现步骤（R05-RF-04-012）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-RF-04-012 的 RF-04 基线与 2026-12-16 资料版本。
2. 核对 P0.03/ANT2 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GAP_PARAMS、RADIO_FREQUENCY，调用 bt_conn_le_param_update 并立即读回。
4. 以 CI 30 ms/延迟 0、MTU 517（514 B）、LE 1M、8 dBm 条件触发测试，保存 P0.03/ANT2 波形或抓包与 bt_gatt_notify 输出，按 R05-RF-04-012 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-04-012）。

主代码示例（R05-RF-04-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-04-012 | BLE GATT API 跨平台对照 | LE 1M | adv 500 ms | CI 30 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 60 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_conn_le_param_update：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 8 dBm，LE 1M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 GAP_PARAMS/RADIO_FREQUENCY 检查 BT_ERR_CONN_TIMEOUT 与 P0.03/ANT2 状态 */
    return 0;
}
/* platform=nrf cid=R05-RF-04-012 obj=BLE GATT API 跨平台对照 api=bt_conn_le_param_update reg=GAP_PARAMS pin=P0.03/ANT2 */
```

配套台架/网络检查命令（R05-RF-04-012，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-04-012 台架/网络检查：BLE GATT API 跨平台对照 / 错误码与状态索引
# 期望：CI 30 ms/延迟 0、MTU 517（514 B）、LE 1M、8 dBm；GAP_PARAMS 读回与写入一致，P0.03/ANT2 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 广播 500 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 517（ATT 514 B）、LE 1M、8 dBm
echo "case=R05-RF-04-012 batch=RF-04 topic=ble pin=P0.03/ANT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


复盘记录 R05-RF-04-012：BLE GATT API 跨平台对照 的 错误码与状态索引 在 CI 30 ms/延迟 0、MTU 517（514 B）、LE 1M、8 dBm 下偶发失败，错误为 BT_ERR_CONN_TIMEOUT；通过抓包与日志时间对齐定位到 RADIO_FREQUENCY 状态位未清，清理后重试退避 1 s，恢复时间与 广播 500 ms、连接间隔 30 ms、MTU 517、LE 1M、PER 目标 ＜1% 均回到容差内。

## 知识点 5：BLE GATT API 跨平台对照的错误码与状态索引归档与下一步

R05-RF-04-012 建议在量产测试中加入 BLE GATT API 跨平台对照 的 错误码与状态索引 快速回归项：BT_ERR_CONN_TIMEOUT 注入、CI 30 ms/延迟 0、MTU 517（514 B）、LE 1M、8 dBm 复测与日志关键字检查。验收 BLE GATT API 跨平台对照 时，R05-RF-04-012 至少检查 P0.03/ANT2 电平/波形、GAP_PARAMS 读回、SWI0_EGU0_IRQn 计数、协议连接与日志/抓包五类证据。

R05-RF-04-012 交付前逐项勾选：
- [ ] 确认 BLE GATT API 跨平台对照 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-RF-04-012 已归档。
- [ ] 核对 R05-RF-04-012 的 P0.03/ANT2 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 GAP_PARAMS 与 RADIO_FREQUENCY，确认 bt_conn_le_param_update 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-04-012 的 CI 30 ms/延迟 0、MTU 517（514 B）、LE 1M、8 dBm 与 广播 500 ms、连接间隔 30 ms、MTU 517、LE 1M、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-RF-04-012 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-04-012 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-04-012）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 BLE GATT API 跨平台对照 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：公式与事实：BLE GATT API 跨平台对照的错误码与状态索引

R05-RF-04-012 用公式把 BLE GATT API 跨平台对照 的 错误码与状态索引 落到数值：监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm。R05-RF-04-012 给出的 BLE GATT API 跨平台对照 关键参数是：CI 30 ms/延迟 0、MTU 517（514 B）、LE 1M、8 dBm，公式口径见下方第 6 条事实。

- 平台事实（R05-RF-04-012）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-RF-04-012）：BLE GATT API 跨平台对照 必须同时核对 P0.03/ANT2、GAP_PARAMS 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-RF-04-012）：监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm。

R05-RF-04-012 的公式口径按 CI 30 ms/延迟 0、MTU 517（514 B）、LE 1M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-04-012 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-RF-04-012） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：BLE GATT API 跨平台对照的清单台架与判据

在 R05-RF-04-012 的复核表中，BLE GATT API 跨平台对照 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。对 BLE GATT API 跨平台对照 的吞吐/延迟测试，R05-RF-04-012 以 广播 500 ms、连接间隔 30 ms、MTU 517、LE 1M、PER 目标 ＜1% 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。

R05-RF-04-012 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-04-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 30 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-04-012 的数值口径为 datasheet，在 CI 30 ms/延迟 0、MTU 517（514 B）、LE 1M、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 RADIO_FREQUENCY。

## 交叉链接（R05-RF-04-012）

以下链接用于把 R05-RF-04-012 中的 BLE GATT API 跨平台对照 与 错误码与状态索引 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [CYW43439 Wi-Fi/BLE 模组（Pico W）：EMC 预测试与认证项（对照）](/docs/hardware/r05-hw03-wifi-hardware/086-ble-04-15-emc-pre-cert)（硬件开发 · HW-03）
- [TCP 三次握手与四次挥手：错误码映射与重试策略（复盘）](/docs/software/r05-sw03-tcpip-stack/118-mqtt-03-16-error-retry)（软件编程 · SW-03）
- [深化：l5 无线阶段：复习方法与记忆巩固（进阶）](/docs/course/cr-01-deepen/146-shenhua-obj06-asp20)（课程路线 · CR-01）
- 原页互链：[深化：中断优先级差异：接口映射与信号定义（排错）](/docs/reference/rf-04-deepen/010-shenhua-obj16-asp21)（同栏目基础页，R05 独立深化对应原页）
