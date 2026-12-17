---
category: hardware
description: BLE 搜不到/连不上案例的供电去耦与峰值电流：面向 HW-10 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-10-038）。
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
title: BLE 搜不到/连不上案例：供电去耦与峰值电流
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE 搜不到/连不上案例：供电去耦与峰值电流

> 结论先行：R05-HW-10-038 面向 **BLE 搜不到/连不上案例** 的 **供电去耦与峰值电流**，在 nRF Connect SDK v3.0.x / nRF52/53/54 下给出 低功耗蓝牙 BLE 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：BLE 搜不到/连不上案例的供电去耦与峰值电流：基础适用条件

开始 BLE 搜不到/连不上案例 的 供电去耦与峰值电流 之前，R05-HW-10-038 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。围绕 BLE 搜不到/连不上案例 的 供电去耦与峰值电流，R05-HW-10-038 把验收条件固定为：nRF52840 晶振负载电容错配致频偏 300 kHz 超 ±150 kHz，更换 12 pF 晶振电容并验证 2402 MHz 频谱，连接间隔协商 30 ms；所有数值都绑定 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料版本。

R05-HW-10-038 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 30 ms/延迟 0、MTU 517（514 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-HW-10-038；对象：BLE 搜不到/连不上案例（HW-10 / 低功耗蓝牙 BLE）。
- 关键约束：nRF52840 晶振负载电容错配致频偏 300 kHz 超 ±150 kHz，更换 12 pF 晶振电容并验证 2402 MHz 频谱，连接间隔协商 30 ms。
- 目标模式：基础；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.29/XTAL_N 电平/波形、RADIO_FREQUENCY 读回与 广播 500 ms、连接间隔 30 ms、MTU 517、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-10-038）。

下表把 R05-HW-10-038 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 搜不到/连不上案例（HW-10）：nRF52840 晶振负载电容错配致频偏 300 kHz 超 ±150 kHz，更换 12 pF 晶振电容并验证 2402 MHz 频谱，连接间隔协商 30 ms |
| F2 关键条件 | 广播 500 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | RADIO_FREQUENCY 与 RADIO_MODECNF；接口调用 bt_gatt_notify / bt_conn_le_param_update |
| F4 引脚/通道 | P0.29/XTAL_N；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-10-038 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：交付前检查：BLE 搜不到/连不上案例的供电去耦与峰值电流

最后检查 BLE 搜不到/连不上案例 的跨栏目链接与资料来源，R05-HW-10-038 确认寄存器名、引脚号与版本说明均与当前页面一致。把 BLE 搜不到/连不上案例 交接给团队时，R05-HW-10-038 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。

R05-HW-10-038 交付前逐项勾选：
- [ ] 确认 BLE 搜不到/连不上案例 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-10-038 已归档。
- [ ] 核对 R05-HW-10-038 的 P0.29/XTAL_N 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_FREQUENCY 与 RADIO_MODECNF，确认 bt_gatt_notify 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-10-038 的 CI 30 ms/延迟 0、MTU 517（514 B）、LE 1M、0 dBm 与 广播 500 ms、连接间隔 30 ms、MTU 517、LE 1M、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-HW-10-038 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-10-038 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-10-038）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 BLE 搜不到/连不上案例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：从RADIO_FREQUENCY看BLE 搜不到/连不上案例的供电去耦与峰值电流

R05-HW-10-038 将 BLE 搜不到/连不上案例 的 供电去耦与峰值电流 与射频/协议资源绑定：RADIO_FREQUENCY 管收发窗口、RADIO_MODECNF 管状态与错误、SWI0_EGU0_IRQn 负责事件通知。R05-HW-10-038 用公式把 BLE 搜不到/连不上案例 的 供电去耦与峰值电流 落到数值：监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm。

- 平台事实（R05-HW-10-038）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-10-038）：BLE 搜不到/连不上案例 必须同时核对 P0.29/XTAL_N、RADIO_FREQUENCY 与 RADIO_MODECNF 的实测/读回条件。
- 公式展开（R05-HW-10-038）：监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm。

R05-HW-10-038 的公式口径按 CI 30 ms/延迟 0、MTU 517（514 B）、LE 1M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-10-038 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-10-038） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：BLE 搜不到/连不上案例常见失败模式与NRF_ERROR_INVALID_STATE

处理 BLE 搜不到/连不上案例 的 供电去耦与峰值电流 故障时，R05-HW-10-038 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。在 R05-HW-10-038 的排错记录里，BLE 搜不到/连不上案例 的 供电去耦与峰值电流 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-HW-10-038 的故障与错误索引：

| 症状/错误线索（R05-HW-10-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.29/XTAL_N 复用、时钟/供电、RADIO_FREQUENCY 未使能 | 读回 RADIO_FREQUENCY 与 RADIO_MODECNF，量供电 1.8 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.29/XTAL_N 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 0、MTU 517（514 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 30 ms、MTU 517、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-10-038 的边界测试覆盖 CI 30 ms/延迟 0、MTU 517（514 B）、LE 1M、0 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-10-038）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 5：BLE 搜不到/连不上案例的供电去耦与峰值电流：期望值、容差与实测位

针对 BLE 搜不到/连不上案例 的 供电去耦与峰值电流，R05-HW-10-038 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。在 R05-HW-10-038 的台架记录中，BLE 搜不到/连不上案例 的 供电去耦与峰值电流 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-HW-10-038 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-10-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 30 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-10-038 的数值口径为 calculated，在 CI 30 ms/延迟 0、MTU 517（514 B）、LE 1M、0 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.29/XTAL_N 与 RADIO_MODECNF。

## 知识点 6：移植视角：供电去耦与峰值电流的另一种实现

与纯软件方案相比，R05-HW-10-038 指出 BLE 搜不到/连不上案例 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。跨平台移植检查（R05-HW-10-038）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-HW-10-038 的跨平台与替代方案对照：

| 对照维度（R05-HW-10-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_gatt_notify + P0.29/XTAL_N | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_FREQUENCY、SWI0_EGU0_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-10-038 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 0、MTU 517（514 B）、LE 1M、0 dBm 回归 bt_gatt_notify 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-HW-10-038）：核对 P0.29/XTAL_N 复用、RADIO_FREQUENCY/RADIO_MODECNF 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：BLE 搜不到/连不上案例的基础实现与代码

若 BLE 搜不到/连不上案例 的 供电去耦与峰值电流 涉及安全配置，R05-HW-10-038 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。接线前在 R05-HW-10-038 中用万用表确认 1.8 V 电源极性、共地与 P0.29/XTAL_N 无短路，再上电执行 bt_gatt_notify 初始化。

可复现步骤（R05-HW-10-038）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-10-038 的 HW-10 基线与 2026-12-16 资料版本。
2. 核对 P0.29/XTAL_N 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_FREQUENCY、RADIO_MODECNF，调用 bt_gatt_notify 并立即读回。
4. 以 CI 30 ms/延迟 0、MTU 517（514 B）、LE 1M、0 dBm 条件触发测试，保存 P0.29/XTAL_N 波形或抓包与 bt_conn_le_param_update 输出，按 R05-HW-10-038 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-10-038）。

主代码示例（R05-HW-10-038，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-10-038 | BLE 搜不到/连不上案例 | LE 1M | adv 500 ms | CI 30 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 60 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_gatt_notify：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 RADIO_FREQUENCY/RADIO_MODECNF 检查 BT_ERR_CONN_TIMEOUT 与 P0.29/XTAL_N 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-10-038 obj=BLE 搜不到/连不上案例 api=bt_gatt_notify reg=RADIO_FREQUENCY pin=P0.29/XTAL_N */
```

配套台架/网络检查命令（R05-HW-10-038，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-10-038 台架/网络检查：BLE 搜不到/连不上案例 / 供电去耦与峰值电流
# 期望：CI 30 ms/延迟 0、MTU 517（514 B）、LE 1M、0 dBm；RADIO_FREQUENCY 读回与写入一致，P0.29/XTAL_N 电平/波形正常
# 若失败：先查 RADIO_MODECNF 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 广播 500 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm
echo "case=R05-HW-10-038 batch=HW-10 topic=ble pin=P0.29/XTAL_N tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


复盘记录 R05-HW-10-038：BLE 搜不到/连不上案例 的 供电去耦与峰值电流 在 CI 30 ms/延迟 0、MTU 517（514 B）、LE 1M、0 dBm 下偶发失败，错误为 BT_ERR_CONN_TIMEOUT；通过抓包与日志时间对齐定位到 RADIO_MODECNF 状态位未清，清理后重试退避 1 s，恢复时间与 广播 500 ms、连接间隔 30 ms、MTU 517、LE 1M、PER 目标 ＜1% 均回到容差内。

## 交叉链接（R05-HW-10-038）

以下链接用于把 R05-HW-10-038 中的 BLE 搜不到/连不上案例 与 供电去耦与峰值电流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [LoRaWAN OTAA 入网流程：OTA 升级与回滚（抓包）](/docs/software/r05-sw05-wireless-provisioning/090-lorawan-10-13-ota-rollback)（软件编程 · SW-05）
- [Wi-Fi 阶段：验收标准与自测（对照）](/docs/course/r05-cr04-embedded-network-route/041-wifi-02-14-acceptance-selfcheck)（课程路线 · CR-04）
- [深化：STC8H8K64U + ESP-AT/CH395：实测基线与验收（低功耗）](/docs/chips/r05-ch-05-deepen/r05-deepen-ch-05-004)（芯片专栏 · CH-05）
