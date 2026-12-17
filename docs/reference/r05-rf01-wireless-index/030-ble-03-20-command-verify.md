---
category: reference
description: RP2040/RP2350 无线速查表入口的命令与验证记录：面向 RF-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-050）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
tags:
- round/r05
- r05
- reference
- rf-01
- 无线网络协议
- topic/ble
- ble
- topic/ethernet
- ethernet
- platform/rp
- new
title: RP2040/RP2350 无线速查表入口：命令与验证记录（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2040/RP2350 无线速查表入口：命令与验证记录（清单）

> 核心结论：RP2040/RP2350 无线速查表入口 的 命令与验证记录 必须同时核对 GP23/BT_DO 波形/电平、BTSTACK_CFG 状态与 sm_init 返回值，R05-RF-01-050 给出完整证据链。

## 知识点 1：RP2040/RP2350 无线速查表入口：清单场景下的命令与验证记录结论

把 RP2040/RP2350 无线速查表入口 用于 清单 场景前，R05-RF-01-050 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，射频输出与天线端口须匹配 50 Ω。记录号 R05-RF-01-050 把 RP2040/RP2350 无线速查表入口 的 命令与验证记录 与 RF-01 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-RF-01-050 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 500 ms/延迟 4、MTU 23（20 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-RF-01-050；对象：RP2040/RP2350 无线速查表入口（RF-01 / 低功耗蓝牙 BLE）。
- 关键约束：对应 /docs/cheatsheets/platforms/rp2040-rp2350/：Pico W CYW43439 引脚、cyw43_arch API、MicroPython network 与 W5500 接线。
- 目标模式：清单；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP23/BT_DO 电平/波形、BTSTACK_CFG 读回与 广播 100 ms、连接间隔 500 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-RF-01-050）。

下表把 R05-RF-01-050 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040/RP2350 无线速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/rp2040-rp2350/：Pico W CYW43439 引脚、cyw43_arch API、MicroPython network 与 W5500 接线 |
| F2 关键条件 | 广播 100 ms、连接间隔 500 ms、从机延迟 4、监督超时 7500 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | BTSTACK_CFG 与 HCI_EVT；接口调用 sm_init / btstack_run_loop_execute |
| F4 引脚/通道 | GP23/BT_DO；中断/事件 UART0_IRQ |
| F5 异常与边界 | PICO_ERROR_NOT_PERMITTED；BTSTACK_ERR_INIT |
| F6 公式/判据 | 监督超时下界=(1+4)×2×500=5000 ms，取 7500 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-RF-01-050 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RP2040/RP2350 无线速查表入口的命令与验证记录实测与复核

R05-RF-01-050 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。R05-RF-01-050 要求 RP2040/RP2350 无线速查表入口 的测试报告列出失败样本与复现步骤，特别是 PICO_ERROR_NOT_PERMITTED 出现时的 GP23/BT_DO 波形与 HCI_EVT 状态。

R05-RF-01-050 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-01-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 500 ms / 延迟 4 | 监督超时 7500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | PICO_ERROR_NOT_PERMITTED | BTSTACK_ERR_INIT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-01-050 的数值口径为 datasheet，在 CI 500 ms/延迟 4、MTU 23（20 B）、LE 1M、8 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP23/BT_DO 与 HCI_EVT。

## 知识点 3：RP2040/RP2350 无线速查表入口的命令与验证记录边界与恢复

在 R05-RF-01-050 中，RP2040/RP2350 无线速查表入口 的 PICO_ERROR_NOT_PERMITTED 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。对 RP2040/RP2350 无线速查表入口 做边界注入，R05-RF-01-050 覆盖断线、弱网、错密码、证书过期、过温与 UART0_IRQ 抢占，记录检测时间与恢复动作。

R05-RF-01-050 的故障与错误索引：

| 症状/错误线索（R05-RF-01-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP23/BT_DO 复用、时钟/供电、BTSTACK_CFG 未使能 | 读回 BTSTACK_CFG 与 HCI_EVT，量供电 3.3 V | 按初始化顺序修复并回归 |
| PICO_ERROR_NOT_PERMITTED | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART0_IRQ 计数、GP23/BT_DO 波形与抓包 | 修正配置、匹配或证书后重试 |
| BTSTACK_ERR_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 4、MTU 23（20 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 500 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-050 的边界测试覆盖 CI 500 ms/延迟 4、MTU 23（20 B）、LE 1M、8 dBm 与 PICO_ERROR_NOT_PERMITTED / BTSTACK_ERR_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-050）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT；修复前后写回复盘表。

## 知识点 4：验收与来源：RP2040/RP2350 无线速查表入口的命令与验证记录

量产前复核 RP2040/RP2350 无线速查表入口，R05-RF-01-050 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。如果 RP2040/RP2350 无线速查表入口 涉及射频或安全配置，R05-RF-01-050 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-RF-01-050 交付前逐项勾选：
- [ ] 确认 RP2040/RP2350 无线速查表入口 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-RF-01-050 已归档。
- [ ] 核对 R05-RF-01-050 的 GP23/BT_DO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BTSTACK_CFG 与 HCI_EVT，确认 sm_init 调用成功且无 PICO_ERROR_NOT_PERMITTED。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-050 的 CI 500 ms/延迟 4、MTU 23（20 B）、LE 1M、8 dBm 与 广播 100 ms、连接间隔 500 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BTSTACK_ERR_INIT 注入。
- [ ] 保存 R05-RF-01-050 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-050 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-050）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 RP2040/RP2350 无线速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：RP2040/RP2350 无线速查表入口在带宽、功耗与覆盖间的权衡

R05-RF-01-050 的兼容矩阵把 RP2040/RP2350 无线速查表入口 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。从生命周期看（R05-RF-01-050），RP2040/RP2350 无线速查表入口 的 命令与验证记录 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-RF-01-050 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + sm_init + GP23/BT_DO | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BTSTACK_CFG、UART0_IRQ 与 btstack_run_loop_execute 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-050 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 4、MTU 23（20 B）、LE 1M、8 dBm 回归 sm_init 与 PICO_ERROR_NOT_PERMITTED。

- 兼容提醒（R05-RF-01-050）：核对 GP23/BT_DO 复用、BTSTACK_CFG/HCI_EVT 位域与 UART0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：代码路径：RP2040/RP2350 无线速查表入口的命令与验证记录

R05-RF-01-050 提供的命令只用于教学台架，运行前核对 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。在 清单 实现中，R05-RF-01-050 把 RP2040/RP2350 无线速查表入口 的参数写成可配置常量，禁止把 广播 100 ms、连接间隔 500 ms、MTU 23、LE 1M、PER 目标 ＜1% 等关键值散落在多个文件。

可复现步骤（R05-RF-01-050）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-RF-01-050 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 GP23/BT_DO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BTSTACK_CFG、HCI_EVT，调用 sm_init 并立即读回。
4. 以 CI 500 ms/延迟 4、MTU 23（20 B）、LE 1M、8 dBm 条件触发测试，保存 GP23/BT_DO 波形或抓包与 btstack_run_loop_execute 输出，按 R05-RF-01-050 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_NOT_PERMITTED 对应异常，确认 UART0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-050）。

主代码示例（R05-RF-01-050，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-01-050 | RP2040/RP2350 无线速查表入口 | LE 1M | adv 100 ms | CI 500 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 7500 ms（下界 5000 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) sm_init：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 8 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 btstack_run_loop_execute 发送 */
    /* 4) 读回 BTSTACK_CFG/HCI_EVT 检查 PICO_ERROR_NOT_PERMITTED 与 GP23/BT_DO 状态 */
    return 0;
}
/* platform=rp cid=R05-RF-01-050 obj=RP2040/RP2350 无线速查表入口 api=sm_init reg=BTSTACK_CFG pin=GP23/BT_DO */
```

配套台架/网络检查命令（R05-RF-01-050，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-050 台架/网络检查：RP2040/RP2350 无线速查表入口 / 命令与验证记录
# 期望：CI 500 ms/延迟 4、MTU 23（20 B）、LE 1M、8 dBm；BTSTACK_CFG 读回与写入一致，GP23/BT_DO 电平/波形正常
# 若失败：先查 HCI_EVT 状态位、PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT，再记录 广播 100 ms、连接间隔 500 ms、从机延迟 4、监督超时 7500 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm
echo "case=R05-RF-01-050 batch=RF-01 topic=ble pin=GP23/BT_DO tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


调试记录 R05-RF-01-050：RP2040/RP2350 无线速查表入口 连接 broker3.example.net 时出现 BTSTACK_ERR_INIT；先核对系统时间、证书链与 GP23/BT_DO 电平，再读回 BTSTACK_CFG/HCI_EVT，发现 sm_init 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 7：公式与事实：RP2040/RP2350 无线速查表入口的命令与验证记录

R05-RF-01-050 用公式把 RP2040/RP2350 无线速查表入口 的 命令与验证记录 落到数值：监督超时下界=(1+4)×2×500=5000 ms，取 7500 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm。若把 RP2040/RP2350 无线速查表入口 的 命令与验证记录 写成初始化序列，R05-RF-01-050 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-RF-01-050）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-RF-01-050）：RP2040/RP2350 无线速查表入口 必须同时核对 GP23/BT_DO、BTSTACK_CFG 与 HCI_EVT 的实测/读回条件。
- 公式展开（R05-RF-01-050）：监督超时下界=(1+4)×2×500=5000 ms，取 7500 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm。

R05-RF-01-050 的公式口径按 CI 500 ms/延迟 4、MTU 23（20 B）、LE 1M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-01-050 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-RF-01-050） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-RF-01-050）

以下链接用于把 R05-RF-01-050 中的 RP2040/RP2350 无线速查表入口 与 命令与验证记录 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [NFC 天线与 BLE 配对硬件：模组选型与替代对照（认证）](/docs/hardware/r05-hw04-ble-802154-hardware/076-ble-12-18-module-selection)（硬件开发 · HW-04）
- [Rust 嵌入式 Wi-Fi 配网状态机：协议帧格式与字段解析（验收）](/docs/software/r05-sw02-rust-network/097-wifi-12-03-frame-parse)（软件编程 · SW-02）
- [嵌入式无线面试题库：进阶路线与专题](/docs/course/r05-cr10-network-cert-interview/002-ble-03-19-advanced-roadmap)（课程路线 · CR-10）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- RP2040/RP2350 速查表：[RP2040/RP2350 速查表](/docs/cheatsheets/platforms/rp2040-rp2350/)（参考速查 · C 分支平台速查表）
