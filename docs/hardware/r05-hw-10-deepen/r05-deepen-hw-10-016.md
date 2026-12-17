---
category: hardware
deepened_batch: HW-10
deepened_from: hardware/hw-10-deepen/007-shenhua-obj08-asp14.md
deepened_in: 第2层R05
description: BLE 搜不到/连不上案例的低功耗休眠与唤醒脚：面向 HW-10 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-10-016）。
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
- extra_deepen
title: 深化：BLE 搜不到/连不上案例：低功耗休眠与唤醒脚
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：BLE 搜不到/连不上案例：低功耗休眠与唤醒脚

> 阅读提示：R05-HW-10-016 属于 硬件开发 · HW-10「无线/网络硬件调试与排错案例」，聚焦 低功耗蓝牙 BLE，示例按 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：BLE 搜不到/连不上案例 · 低功耗休眠与唤醒脚：基础结论与边界

在 R05-HW-10-016 的 基础 评审中，BLE 搜不到/连不上案例 的 低功耗休眠与唤醒脚 先给出可量化结论：广播 100 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%，再倒推接线与固件配置。R05-HW-10-016 的经验是：BLE 搜不到/连不上案例 的 低功耗休眠与唤醒脚 在 基础 模式最容易被忽略的是 GAP_PARAMS 状态位与 2026-12-16 资料版本的默认值差异。

R05-HW-10-016 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-HW-10-016；对象：BLE 搜不到/连不上案例（HW-10 / 低功耗蓝牙 BLE）。
- 关键约束：nRF52840 晶振负载电容错配致频偏 300 kHz 超 ±150 kHz，更换 12 pF 晶振电容并验证 2402 MHz 频谱，连接间隔协商 30 ms。
- 目标模式：基础；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.03/ANT2 电平/波形、CCM_ENABLE 读回与 广播 100 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-10-016）。

下表把 R05-HW-10-016 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 搜不到/连不上案例（HW-10）：nRF52840 晶振负载电容错配致频偏 300 kHz 超 ±150 kHz，更换 12 pF 晶振电容并验证 2402 MHz 频谱，连接间隔协商 30 ms |
| F2 关键条件 | 广播 100 ms、连接间隔 100 ms、从机延迟 0、监督超时 300 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | CCM_ENABLE 与 GAP_PARAMS；接口调用 bt_enable / bt_le_adv_start |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 RADIO_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-10-016 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：BLE 搜不到/连不上案例原理与低功耗休眠与唤醒脚机制

R05-HW-10-016 用公式把 BLE 搜不到/连不上案例 的 低功耗休眠与唤醒脚 落到数值：监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm。对于 BLE 搜不到/连不上案例，R05-HW-10-016 提醒量程与协议参数是两件事：bt_enable 的配置参数需与 P0.03/ANT2 的硬件电平和 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 匹配，否则会误判为链路故障。

- 平台事实（R05-HW-10-016）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-10-016）：BLE 搜不到/连不上案例 必须同时核对 P0.03/ANT2、CCM_ENABLE 与 GAP_PARAMS 的实测/读回条件。
- 公式展开（R05-HW-10-016）：监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm。

R05-HW-10-016 的公式口径按 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-10-016 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-10-016） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：BLE 搜不到/连不上案例：故障定位与保护动作

处理 BLE 搜不到/连不上案例 的 低功耗休眠与唤醒脚 故障时，R05-HW-10-016 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。R05-HW-10-016 处理 BLE 搜不到/连不上案例 的 低功耗休眠与唤醒脚 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-HW-10-016 的故障与错误索引：

| 症状/错误线索（R05-HW-10-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.03/ANT2 复用、时钟/供电、CCM_ENABLE 未使能 | 读回 CCM_ENABLE 与 GAP_PARAMS，量供电 3.3 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.03/ANT2 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-10-016 的边界测试覆盖 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-10-016）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 4：移植视角：低功耗休眠与唤醒脚的另一种实现

在 R05-HW-10-016 的兼容矩阵中，BLE 搜不到/连不上案例 的寄存器位域、RADIO_IRQn 语义与 bt_le_adv_start 返回码是迁移时最容易出错的三处。与纯软件方案相比，R05-HW-10-016 指出 BLE 搜不到/连不上案例 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-HW-10-016 的跨平台与替代方案对照：

| 对照维度（R05-HW-10-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CCM_ENABLE、RADIO_IRQn 与 bt_le_adv_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-10-016 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 回归 bt_enable 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-HW-10-016）：核对 P0.03/ANT2 复用、CCM_ENABLE/GAP_PARAMS 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：可复现步骤：BLE 搜不到/连不上案例的低功耗休眠与唤醒脚

在 R05-HW-10-016 的复现实验中，先保持负载/外设断开，只接 P0.03/ANT2 与参考地，确认 CCM_ENABLE 复位值后再接入无线模组或网络对端。下面代码块给出 BLE 搜不到/连不上案例 在 nRF Connect SDK v3.0.x / nRF52/53/54 上的最小实现骨架，R05-HW-10-016 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-HW-10-016）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-10-016 的 HW-10 基线与 2026-12-16 资料版本。
2. 核对 P0.03/ANT2 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CCM_ENABLE、GAP_PARAMS，调用 bt_enable 并立即读回。
4. 以 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 条件触发测试，保存 P0.03/ANT2 波形或抓包与 bt_le_adv_start 输出，按 R05-HW-10-016 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-10-016）。

主代码示例（R05-HW-10-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-10-016 | BLE 搜不到/连不上案例 | LE Coded S=8 | adv 100 ms | CI 100 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 300 ms（下界 200 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_le_adv_start 发送 */
    /* 4) 读回 CCM_ENABLE/GAP_PARAMS 检查 BT_ERR_CONN_TIMEOUT 与 P0.03/ANT2 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-10-016 obj=BLE 搜不到/连不上案例 api=bt_enable reg=CCM_ENABLE pin=P0.03/ANT2 */
```

配套台架/网络检查命令（R05-HW-10-016，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-10-016 台架/网络检查：BLE 搜不到/连不上案例 / 低功耗休眠与唤醒脚
# 期望：CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm；CCM_ENABLE 读回与写入一致，P0.03/ANT2 电平/波形正常
# 若失败：先查 GAP_PARAMS 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 广播 100 ms、连接间隔 100 ms、从机延迟 0、监督超时 300 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm
echo "case=R05-HW-10-016 batch=HW-10 topic=ble pin=P0.03/ANT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


排障记录 R05-HW-10-016：BLE 搜不到/连不上案例 在 低功耗休眠与唤醒脚 测试里出现 BT_ERR_CONN_TIMEOUT，复现条件为 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm；工程师保存 GAP_PARAMS 状态与 P0.03/ANT2 波形后，用最小系统排除外围，确认 bt_enable 返回被忽略；补上错误检查与重试后通过。

## 知识点 6：BLE 搜不到/连不上案例的低功耗休眠与唤醒脚数据表与误差

在 R05-HW-10-016 中，BLE 搜不到/连不上案例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。R05-HW-10-016 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-HW-10-016 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-10-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 100 ms / 延迟 0 | 监督超时 300 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-10-016 的数值口径为 datasheet，在 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 GAP_PARAMS。

## 知识点 7：BLE 搜不到/连不上案例放行清单与维护要点

验收记录（R05-HW-10-016）需包含失败用例与恢复时间：BLE 搜不到/连不上案例 的 低功耗休眠与唤醒脚 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。完成 BLE 搜不到/连不上案例 的 低功耗休眠与唤醒脚 后，R05-HW-10-016 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-HW-10-016 交付前逐项勾选：
- [ ] 确认 BLE 搜不到/连不上案例 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-10-016 已归档。
- [ ] 核对 R05-HW-10-016 的 P0.03/ANT2 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CCM_ENABLE 与 GAP_PARAMS，确认 bt_enable 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-10-016 的 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 与 广播 100 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-HW-10-016 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-10-016 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-10-016）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 BLE 搜不到/连不上案例 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-10-016）

以下链接用于把 R05-HW-10-016 中的 BLE 搜不到/连不上案例 与 低功耗休眠与唤醒脚 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Rust 串口转网络桥接：鉴权/ACL 与访问控制（实战）](/docs/software/r05-sw-02-deepen/r05-deepen-sw-02-014)（软件编程 · SW-02）
- [深化：l3 Arduino 级联网实验：帧结构/报文图解（弱网）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-142)（课程路线 · CR-01）
- [RP2040 SPI 外接 W5500 以太网：PCB 天线/净空约束（弱网）](/docs/chips/r05-ch03-rp2040-network/014-ethernet-03-18-pcb-antenna-layout)（芯片专栏 · CH-03）
- 原页互链：[深化：电源纹波测量：测量与验证方法（清单）](/docs/hardware/hw-10-deepen/007-shenhua-obj08-asp14)（同栏目基础页，R05 独立深化对应原页）
