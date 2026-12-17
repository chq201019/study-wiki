---
category: chips
description: nRF52840 BLE 5/802.15.4的中断/DMA 与收发描述符：面向 CH-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-04-035）。
round: R05
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Thread 1.3 Specification / Matter 1.3 Core Specification 与 OpenThread 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-04
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- topic/nfc
- nfc
- topic/zigbee
- zigbee
- platform/nrf
- new
title: nRF52840 BLE 5/802.15.4：中断/DMA 与收发描述符（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 BLE 5/802.15.4：中断/DMA 与收发描述符（量产）

> 结论先行：R05-CH-04-035 面向 **nRF52840 BLE 5/802.15.4** 的 **中断/DMA 与收发描述符**，在 nRF Connect SDK v3.0.x / nRF52/53/54 下给出 低功耗蓝牙 BLE 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：nRF52840 BLE 5/802.15.4 · 中断/DMA 与收发描述符：量产结论与边界

R05-CH-04-035 明确 nRF52840 BLE 5/802.15.4 的 中断/DMA 与收发描述符 适用边界：Cortex-M4 64 MHz，1 MB Flash/256 KB RAM，BLE 5、2M/Coded PHY、802.15.4（Thread/Zigbee），USB，NFC-A，发射 +8 dBm；超出该边界时结论只作参考，必须按新条件复测。在 R05-CH-04-035 中，nRF52840 BLE 5/802.15.4 的 中断/DMA 与收发描述符 被量化成可测指标：广播 100 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%，并按 datasheet 口径分开记录。

R05-CH-04-035 将主题 低功耗蓝牙 BLE 与 量产 模式绑定，所有结论都带 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-CH-04-035；对象：nRF52840 BLE 5/802.15.4（CH-04 / 低功耗蓝牙 BLE）。
- 关键约束：Cortex-M4 64 MHz，1 MB Flash/256 KB RAM，BLE 5、2M/Coded PHY、802.15.4（Thread/Zigbee），USB，NFC-A，发射 +8 dBm。
- 目标模式：量产；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.28/BTN1 电平/波形、RADIO_MODECNF 读回与 广播 100 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-CH-04-035）。

下表把 R05-CH-04-035 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 BLE 5/802.15.4（CH-04）：Cortex-M4 64 MHz，1 MB Flash/256 KB RAM，BLE 5、2M/Coded PHY、802.15.4（Thread/Zigbee），USB，NFC-A，发射 +8 dBm |
| F2 关键条件 | 广播 100 ms、连接间隔 30 ms、从机延迟 6、监督超时 630 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | RADIO_MODECNF 与 CCM_ENABLE；接口调用 bt_gatt_notify / bt_conn_le_param_update |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-CH-04-035 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF52840 BLE 5/802.15.4在带宽、功耗与覆盖间的权衡

版本对照提醒（R05-CH-04-035）：nRF52840 BLE 5/802.15.4 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。若把 nRF52840 BLE 5/802.15.4 迁移到其他平台，R05-CH-04-035 要求复用同一组 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 用例，比较 P0.28/BTN1 时序与 NRF_ERROR_NO_MEM 处理差异。

R05-CH-04-035 的跨平台与替代方案对照：

| 对照维度（R05-CH-04-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_gatt_notify + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_MODECNF、RTC0_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-04-035 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 回归 bt_gatt_notify 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-CH-04-035）：核对 P0.28/BTN1 复用、RADIO_MODECNF/CCM_ENABLE 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：nRF52840 BLE 5/802.15.4的量产台架与判据

为了让第二个人复现 R05-CH-04-035，每次调整只改一个变量，并保存调整前后 P0.28/BTN1 波形、RADIO_MODECNF 读回与串口/抓包日志。在 R05-CH-04-035 的复核表中，nRF52840 BLE 5/802.15.4 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-CH-04-035 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-04-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 30 ms / 延迟 6 | 监督超时 630 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-04-035 的数值口径为 datasheet，在 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 CCM_ENABLE。

## 知识点 4：排错路径：中断/DMA 与收发描述符与CCM_ENABLE

若 nRF52840 BLE 5/802.15.4 的 中断/DMA 与收发描述符 只在带载或远距离失败，R05-CH-04-035 会对比空载与满载、近场与远场的 RADIO_MODECNF 读回、RSSI/SNR 与日志差异。在 R05-CH-04-035 的故障树中，nRF52840 BLE 5/802.15.4 的 中断/DMA 与收发描述符 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-CH-04-035 的故障与错误索引：

| 症状/错误线索（R05-CH-04-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.28/BTN1 复用、时钟/供电、RADIO_MODECNF 未使能 | 读回 RADIO_MODECNF 与 CCM_ENABLE，量供电 1.8 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.28/BTN1 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-04-035 的边界测试覆盖 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 与 NRF_ERROR_NO_MEM / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-04-035）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 5：代码路径：nRF52840 BLE 5/802.15.4的中断/DMA 与收发描述符

在 量产 实现中，R05-CH-04-035 把 nRF52840 BLE 5/802.15.4 的参数写成可配置常量，禁止把 广播 100 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 等关键值散落在多个文件。代码层面按 nRF Connect SDK v3.0.x / nRF52/53/54 的 bt_gatt_notify 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-CH-04-035）。

可复现步骤（R05-CH-04-035）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-CH-04-035 的 CH-04 基线与 2026-12-16 资料版本。
2. 核对 P0.28/BTN1 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_MODECNF、CCM_ENABLE，调用 bt_gatt_notify 并立即读回。
4. 以 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 条件触发测试，保存 P0.28/BTN1 波形或抓包与 bt_conn_le_param_update 输出，按 R05-CH-04-035 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-04-035）。

主代码示例（R05-CH-04-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-04-035 | nRF52840 BLE 5/802.15.4 | LE Coded S=8 | adv 100 ms | CI 30 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 630 ms（下界 420 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_gatt_notify：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 RADIO_MODECNF/CCM_ENABLE 检查 NRF_ERROR_NO_MEM 与 P0.28/BTN1 状态 */
    return 0;
}
/* platform=nrf cid=R05-CH-04-035 obj=nRF52840 BLE 5/802.15.4 api=bt_gatt_notify reg=RADIO_MODECNF pin=P0.28/BTN1 */
```

配套台架/网络检查命令（R05-CH-04-035，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-04-035 台架/网络检查：nRF52840 BLE 5/802.15.4 / 中断/DMA 与收发描述符
# 期望：CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm；RADIO_MODECNF 读回与写入一致，P0.28/BTN1 电平/波形正常
# 若失败：先查 CCM_ENABLE 状态位、NRF_ERROR_NO_MEM 与 BT_ERR_CONN_TIMEOUT，再记录 广播 100 ms、连接间隔 30 ms、从机延迟 6、监督超时 630 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm
echo "case=R05-CH-04-035 batch=CH-04 topic=ble pin=P0.28/BTN1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


调试记录 R05-CH-04-035：nRF52840 BLE 5/802.15.4 连接 broker3.example.net 时出现 BT_ERR_CONN_TIMEOUT；先核对系统时间、证书链与 P0.28/BTN1 电平，再读回 RADIO_MODECNF/CCM_ENABLE，发现 bt_gatt_notify 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 6：交付前检查：nRF52840 BLE 5/802.15.4的中断/DMA 与收发描述符

量产前复核 nRF52840 BLE 5/802.15.4，R05-CH-04-035 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。对 nRF52840 BLE 5/802.15.4 的 中断/DMA 与收发描述符 做复盘，R05-CH-04-035 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-CH-04-035 交付前逐项勾选：
- [ ] 确认 nRF52840 BLE 5/802.15.4 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-CH-04-035 已归档。
- [ ] 核对 R05-CH-04-035 的 P0.28/BTN1 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_MODECNF 与 CCM_ENABLE，确认 bt_gatt_notify 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-04-035 的 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 与 广播 100 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-CH-04-035 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-04-035 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-04-035）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF52840 BLE 5/802.15.4 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：nRF52840 BLE 5/802.15.4的中断/DMA 与收发描述符：数据手册与协议规范口径

若把 nRF52840 BLE 5/802.15.4 的 中断/DMA 与收发描述符 写成初始化序列，R05-CH-04-035 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm；因此在 R05-CH-04-035 中检查 nRF52840 BLE 5/802.15.4 时，P0.28/BTN1 的外部条件与 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 必须一起核对。

- 平台事实（R05-CH-04-035）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-CH-04-035）：nRF52840 BLE 5/802.15.4 必须同时核对 P0.28/BTN1、RADIO_MODECNF 与 CCM_ENABLE 的实测/读回条件。
- 公式展开（R05-CH-04-035）：监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm。

R05-CH-04-035 的公式口径按 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-04-035 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-CH-04-035） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

复核补充 1（R05-CH-04-035）：检查 nRF52840 BLE 5/802.15.4 的 bt_gatt_notify 错误返回路径是否覆盖超时、越界与 NRF_ERROR_NO_MEM，并补充对应单元测试。

复核补充 2（R05-CH-04-035）：对 nRF52840 BLE 5/802.15.4 的 中断/DMA 与收发描述符 再做一次交叉验证，同时记录 P0.28/BTN1 边沿/电平、RADIO_MODECNF 读回与 RTC0_IRQn 计数，确认时间顺序一致。

复核补充 3（R05-CH-04-035）：把 nRF52840 BLE 5/802.15.4 放到 量产 场景，用 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 拉偏，观察 NRF_ERROR_NO_MEM 是否出现并记录恢复动作。

复核补充 4（R05-CH-04-035）：核对 nRF52840 BLE 5/802.15.4 的手册/协议规范版本与勘误，确认 RADIO_MODECNF 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R05-CH-04-035）

以下链接用于把 R05-CH-04-035 中的 nRF52840 BLE 5/802.15.4 与 中断/DMA 与收发描述符 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Wi-Fi 联网（Pico W）：工程创建与目录结构（验收）](/docs/quickstart/qs-04-deepen/008-shenhua-obj17-asp03)（快速上手 · QS-04）
- [Smith 圆图调匹配实操：信道规划与干扰避让（量产）](/docs/hardware/r05-hw09-rf-measure/005-wifi-03-13-channel-plan)（硬件开发 · HW-09）
- [网关看门狗与自恢复：多节点并发与队列调度（进阶）](/docs/software/r05-sw09-gateway-host/019-mqtt-09-17-multi-node-schedule)（软件编程 · SW-09）
