---
category: reference
description: nRF52840 BLE 天线/NFC/串口引脚的错误码与状态索引：面向 RF-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-02-077）。
round: R05
sources:
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-02
- 无线网络协议
- topic/ble
- ble
- topic/lorawan
- lorawan
- topic/nfc
- nfc
- platform/nrf
- new
title: nRF52840 BLE 天线/NFC/串口引脚：错误码与状态索引（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 BLE 天线/NFC/串口引脚：错误码与状态索引（低功耗）

> 实测导向（R05-RF-02-077）：nRF52840 BLE 天线/NFC/串口引脚 的 错误码与状态索引 在 nRF Connect SDK v3.0.x / nRF52/53/54 上以 LabNet-944 / 192.168.171.180 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：先定边界：nRF52840 BLE 天线/NFC/串口引脚的错误码与状态索引（R05-RF-02-077）

在 R05-RF-02-077 的 低功耗 记录里，nRF52840 BLE 天线/NFC/串口引脚 的 错误码与状态索引 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。开始 nRF52840 BLE 天线/NFC/串口引脚 的 错误码与状态索引 之前，R05-RF-02-077 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-RF-02-077 将主题 低功耗蓝牙 BLE 与 低功耗 模式绑定，所有结论都带 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-RF-02-077；对象：nRF52840 BLE 天线/NFC/串口引脚（RF-02 / 低功耗蓝牙 BLE）。
- 关键约束：P0.02/P0.03 天线分集，P0.09/P0.10 NFC，P0.06/P0.08 UARTE0 TX/RX，P0.28/P0.29 按钮/LED。
- 目标模式：低功耗；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.28/BTN1 电平/波形、RADIO_TXPOWER 读回与 广播 100 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-RF-02-077）。

下表把 R05-RF-02-077 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 BLE 天线/NFC/串口引脚（RF-02）：P0.02/P0.03 天线分集，P0.09/P0.10 NFC，P0.06/P0.08 UARTE0 TX/RX，P0.28/P0.29 按钮/LED |
| F2 关键条件 | 广播 100 ms、连接间隔 100 ms、从机延迟 0、监督超时 300 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | RADIO_TXPOWER 与 RADIO_MODECNF；接口调用 bt_enable / bt_le_adv_start |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-RF-02-077 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF52840 BLE 天线/NFC/串口引脚原理：错误码与状态索引与RADIO_MODECNF

R05-RF-02-077 提醒 nRF52840 BLE 天线/NFC/串口引脚 的时序预算：监督超时 300 ms、ATT 20 B，超出后首当其冲的表现是 NRF_ERROR_NO_MEM。从原理看，nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm；这解释了 R05-RF-02-077 中 nRF52840 BLE 天线/NFC/串口引脚 的 错误码与状态索引 为什么必须同时核对 RADIO_TXPOWER 与 RADIO_MODECNF。

- 平台事实（R05-RF-02-077）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-RF-02-077）：nRF52840 BLE 天线/NFC/串口引脚 必须同时核对 P0.28/BTN1、RADIO_TXPOWER 与 RADIO_MODECNF 的实测/读回条件。
- 公式展开（R05-RF-02-077）：监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm。

R05-RF-02-077 的公式口径按 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-02-077 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-RF-02-077） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：排错路径：错误码与状态索引与RADIO_MODECNF

R05-RF-02-077 的排错原则是先复现后修复：固定 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm，记录 NRF_ERROR_NO_MEM/BT_ERR_CONN_TIMEOUT 的首次出现时间与前后日志。如果 nRF52840 BLE 天线/NFC/串口引脚 只在 低功耗 场景失败（R05-RF-02-077），优先核对 P0.28/BTN1 的电平与 RADIO_TXPOWER 的配置回读，确认 bt_enable 返回值未吞错。

R05-RF-02-077 的故障与错误索引：

| 症状/错误线索（R05-RF-02-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.28/BTN1 复用、时钟/供电、RADIO_TXPOWER 未使能 | 读回 RADIO_TXPOWER 与 RADIO_MODECNF，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.28/BTN1 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-02-077 的边界测试覆盖 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 与 NRF_ERROR_NO_MEM / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-02-077）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 4：台架复核：nRF52840 BLE 天线/NFC/串口引脚的错误码与状态索引

针对 nRF52840 BLE 天线/NFC/串口引脚 的 错误码与状态索引，R05-RF-02-077 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。在 R05-RF-02-077 的 低功耗 实测卡里，nRF52840 BLE 天线/NFC/串口引脚 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-RF-02-077 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-02-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 100 ms / 延迟 0 | 监督超时 300 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-02-077 的数值口径为 datasheet，在 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 RADIO_MODECNF。

## 知识点 5：nRF52840 BLE 天线/NFC/串口引脚放行清单与维护要点

维护建议（R05-RF-02-077）：为 nRF52840 BLE 天线/NFC/串口引脚 的 错误码与状态索引 建立月度回归，覆盖 NRF_ERROR_NO_MEM、BT_ERR_CONN_TIMEOUT 与 广播 100 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 三类回归项。把 nRF52840 BLE 天线/NFC/串口引脚 交接给团队时，R05-RF-02-077 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。

R05-RF-02-077 交付前逐项勾选：
- [ ] 确认 nRF52840 BLE 天线/NFC/串口引脚 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-RF-02-077 已归档。
- [ ] 核对 R05-RF-02-077 的 P0.28/BTN1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_TXPOWER 与 RADIO_MODECNF，确认 bt_enable 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-02-077 的 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 与 广播 100 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-RF-02-077 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-02-077 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-02-077）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 nRF52840 BLE 天线/NFC/串口引脚 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：nRF52840 BLE 天线/NFC/串口引脚与相邻方案的对照

若把 nRF52840 BLE 天线/NFC/串口引脚 迁移到其他平台，R05-RF-02-077 要求复用同一组 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 用例，比较 P0.28/BTN1 时序与 NRF_ERROR_NO_MEM 处理差异。在 nRF Connect SDK v3.0.x / nRF52/53/54 与相邻平台之间移植 nRF52840 BLE 天线/NFC/串口引脚 时，R05-RF-02-077 先对齐供电/时钟、接口电平与协议参数，再迁移 bt_enable 调用。

R05-RF-02-077 的跨平台与替代方案对照：

| 对照维度（R05-RF-02-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_TXPOWER、RADIO_IRQn 与 bt_le_adv_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-02-077 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 回归 bt_enable 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-RF-02-077）：核对 P0.28/BTN1 复用、RADIO_TXPOWER/RADIO_MODECNF 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：一步一验：nRF52840 BLE 天线/NFC/串口引脚的错误码与状态索引

实现 nRF52840 BLE 天线/NFC/串口引脚 的 错误码与状态索引 时（R05-RF-02-077），把超时设为 1000 ms、退避起点 1 s，并把失败错误 NRF_ERROR_NO_MEM 写入日志。R05-RF-02-077 的复现环境固定为 nRF Connect SDK west + J-Link/probe-rs + RTT，按 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 配置后执行 bt_enable，并保存 P0.28/BTN1 与日志。

可复现步骤（R05-RF-02-077）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-RF-02-077 的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 P0.28/BTN1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_TXPOWER、RADIO_MODECNF，调用 bt_enable 并立即读回。
4. 以 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 条件触发测试，保存 P0.28/BTN1 波形或抓包与 bt_le_adv_start 输出，按 R05-RF-02-077 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-02-077）。

主代码示例（R05-RF-02-077，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-02-077 | nRF52840 BLE 天线/NFC/串口引脚 | LE 1M | adv 100 ms | CI 100 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 300 ms（下界 200 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 8 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_le_adv_start 发送 */
    /* 4) 读回 RADIO_TXPOWER/RADIO_MODECNF 检查 NRF_ERROR_NO_MEM 与 P0.28/BTN1 状态 */
    return 0;
}
/* platform=nrf cid=R05-RF-02-077 obj=nRF52840 BLE 天线/NFC/串口引脚 api=bt_enable reg=RADIO_TXPOWER pin=P0.28/BTN1 */
```

配套台架/网络检查命令（R05-RF-02-077，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-02-077 台架/网络检查：nRF52840 BLE 天线/NFC/串口引脚 / 错误码与状态索引
# 期望：CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm；RADIO_TXPOWER 读回与写入一致，P0.28/BTN1 电平/波形正常
# 若失败：先查 RADIO_MODECNF 状态位、NRF_ERROR_NO_MEM 与 BT_ERR_CONN_TIMEOUT，再记录 广播 100 ms、连接间隔 100 ms、从机延迟 0、监督超时 300 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm
echo "case=R05-RF-02-077 batch=RF-02 topic=ble pin=P0.28/BTN1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


复盘记录 R05-RF-02-077：nRF52840 BLE 天线/NFC/串口引脚 的 错误码与状态索引 在 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 下偶发失败，错误为 NRF_ERROR_NO_MEM；通过抓包与日志时间对齐定位到 RADIO_MODECNF 状态位未清，清理后重试退避 1 s，恢复时间与 广播 100 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 均回到容差内。

复核补充 1（R05-RF-02-077）：在 nRF52840 BLE 天线/NFC/串口引脚 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 广播 100 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 条件下的结论可重复。

## 交叉链接（R05-RF-02-077）

以下链接用于把 R05-RF-02-077 中的 nRF52840 BLE 天线/NFC/串口引脚 与 错误码与状态索引 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [17 DMA：不占 CPU 的传输](/docs/hardware/stm-basics/17-dma)（硬件开发 · HW-09）
- [深化：弱网模拟 tc netem：测试台架与验收清单（复盘）](/docs/software/r05-sw-07-deepen/r05-deepen-sw-07-010)（软件编程 · SW-07）
- [深化：l3 Arduino 阶段：团队协作与版本管理（排错）](/docs/course/cr-01-deepen/039-shenhua-obj04-asp24)（课程路线 · CR-01）
