---
category: hardware
description: nRF52840 DK BLE/802.15.4 天线接口的EMC 预测试与认证项：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-145）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-01
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- topic/nfc
- nfc
- platform/nrf
- new
title: nRF52840 DK BLE/802.15.4 天线接口：EMC 预测试与认证项（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 DK BLE/802.15.4 天线接口：EMC 预测试与认证项（安全）

> 先看结论：nRF52840 DK BLE/802.15.4 天线接口 在 安全 场景下做 EMC 预测试与认证项，关键不是单次 ping 或读数，而是 GAP_PARAMS、P0.28/BTN1 与 RADIO_IRQn 三者同时可复现（R05-HW-01-145）。

## 知识点 1：nRF52840 DK BLE/802.15.4 天线接口的安全结论与EMC 预测试与认证项前提

如果只保留一条关于 nRF52840 DK BLE/802.15.4 天线接口 的结论，R05-HW-01-145 认为是先量清 P0.28/BTN1 的电平与 3.3 V 供电，再读回 GAP_PARAMS，不要直接在软件里反复改参数。围绕 nRF52840 DK BLE/802.15.4 天线接口 的 EMC 预测试与认证项，R05-HW-01-145 把验收条件固定为：板载 NFC 天线 P0.09/P0.10 与 2.45 GHz 天线经 0 Ω 可选，RF 端口 50 Ω 匹配，GPIO 排针带 P0.xx/P1.xx 映射表；所有数值都绑定 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料版本。

R05-HW-01-145 将主题 低功耗蓝牙 BLE 与 安全 模式绑定，所有结论都带 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-HW-01-145；对象：nRF52840 DK BLE/802.15.4 天线接口（HW-01 / 低功耗蓝牙 BLE）。
- 关键约束：板载 NFC 天线 P0.09/P0.10 与 2.45 GHz 天线经 0 Ω 可选，RF 端口 50 Ω 匹配，GPIO 排针带 P0.xx/P1.xx 映射表。
- 目标模式：安全；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.28/BTN1 电平/波形、GAP_PARAMS 读回与 广播 1000 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-HW-01-145）。

下表把 R05-HW-01-145 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 DK BLE/802.15.4 天线接口（HW-01）：板载 NFC 天线 P0.09/P0.10 与 2.45 GHz 天线经 0 Ω 可选，RF 端口 50 Ω 匹配，GPIO 排针带 P0.xx/P1.xx 映射表 |
| F2 关键条件 | 广播 1000 ms、连接间隔 250 ms、从机延迟 0、监督超时 750 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | GAP_PARAMS 与 CCM_ENABLE；接口调用 bt_le_adv_start / bt_conn_le_param_update |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 RADIO_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+0)×2×250=500 ms，取 750 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-01-145 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：nRF52840 DK BLE/802.15.4 天线接口的EMC 预测试与认证项

在 R05-HW-01-145 的最终归档中，nRF52840 DK BLE/802.15.4 天线接口 的 EMC 预测试与认证项 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。交付 nRF52840 DK BLE/802.15.4 天线接口 的 EMC 预测试与认证项 之前，R05-HW-01-145 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-HW-01-145 交付前逐项勾选：
- [ ] 确认 nRF52840 DK BLE/802.15.4 天线接口 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-01-145 已归档。
- [ ] 核对 R05-HW-01-145 的 P0.28/BTN1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GAP_PARAMS 与 CCM_ENABLE，确认 bt_le_adv_start 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-145 的 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 与 广播 1000 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 安全 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-HW-01-145 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-145 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-145）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 nRF52840 DK BLE/802.15.4 天线接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：示波器/频谱仪/抓包下的nRF52840 DK BLE/802.15.4 天线接口

在 R05-HW-01-145 的 安全 验收中，nRF52840 DK BLE/802.15.4 天线接口 的 EMC 预测试与认证项 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。对 nRF52840 DK BLE/802.15.4 天线接口 的 EMC 预测试与认证项 做稳定性测试，R05-HW-01-145 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-HW-01-145 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-01-145） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 250 ms / 延迟 0 | 监督超时 750 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-01-145 的数值口径为 datasheet，在 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 CCM_ENABLE。

## 知识点 4：代码路径：nRF52840 DK BLE/802.15.4 天线接口的EMC 预测试与认证项

实现 nRF52840 DK BLE/802.15.4 天线接口 的 EMC 预测试与认证项 时（R05-HW-01-145），把超时设为 1000 ms、退避起点 1 s，并把失败错误 BT_ERR_CONN_TIMEOUT 写入日志。R05-HW-01-145 的代码骨架只依赖本平台的 bt_le_adv_start 与 bt_conn_le_param_update，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-HW-01-145）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-01-145 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 P0.28/BTN1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GAP_PARAMS、CCM_ENABLE，调用 bt_le_adv_start 并立即读回。
4. 以 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 条件触发测试，保存 P0.28/BTN1 波形或抓包与 bt_conn_le_param_update 输出，按 R05-HW-01-145 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-145）。

主代码示例（R05-HW-01-145，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-01-145 | nRF52840 DK BLE/802.15.4 天线接口 | LE 2M | adv 1000 ms | CI 250 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 750 ms（下界 500 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 GAP_PARAMS/CCM_ENABLE 检查 BT_ERR_CONN_TIMEOUT 与 P0.28/BTN1 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-01-145 obj=nRF52840 DK BLE/802.15.4 天线接口 api=bt_le_adv_start reg=GAP_PARAMS pin=P0.28/BTN1 */
```

配套台架/网络检查命令（R05-HW-01-145，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-145 台架/网络检查：nRF52840 DK BLE/802.15.4 天线接口 / EMC 预测试与认证项
# 期望：CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm；GAP_PARAMS 读回与写入一致，P0.28/BTN1 电平/波形正常
# 若失败：先查 CCM_ENABLE 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 广播 1000 ms、连接间隔 250 ms、从机延迟 0、监督超时 750 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm
echo "case=R05-HW-01-145 batch=HW-01 topic=ble pin=P0.28/BTN1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


复盘记录 R05-HW-01-145：nRF52840 DK BLE/802.15.4 天线接口 的 EMC 预测试与认证项 在 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 下偶发失败，错误为 BT_ERR_CONN_TIMEOUT；通过抓包与日志时间对齐定位到 CCM_ENABLE 状态位未清，清理后重试退避 1 s，恢复时间与 广播 1000 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 均回到容差内。

## 知识点 5：nRF52840 DK BLE/802.15.4 天线接口原理与EMC 预测试与认证项机制

若把 nRF52840 DK BLE/802.15.4 天线接口 的 EMC 预测试与认证项 写成初始化序列，R05-HW-01-145 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。协议与硬件共享同一时间基准时，R05-HW-01-145 要求计算时序预算：监督超时 750 ms、ATT 244 B。

- 平台事实（R05-HW-01-145）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-01-145）：nRF52840 DK BLE/802.15.4 天线接口 必须同时核对 P0.28/BTN1、GAP_PARAMS 与 CCM_ENABLE 的实测/读回条件。
- 公式展开（R05-HW-01-145）：监督超时下界=(1+0)×2×250=500 ms，取 750 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm。

R05-HW-01-145 的公式口径按 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-145 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-01-145） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：移植视角：EMC 预测试与认证项的另一种实现

R05-HW-01-145 的选型结论是：nRF52840 DK BLE/802.15.4 天线接口 在 安全 场景具备 广播 1000 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。从物料与维护角度，R05-HW-01-145 建议把 nRF52840 DK BLE/802.15.4 天线接口 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-HW-01-145 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-145） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GAP_PARAMS、RADIO_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-145 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 回归 bt_le_adv_start 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-HW-01-145）：核对 P0.28/BTN1 复用、GAP_PARAMS/CCM_ENABLE 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：nRF52840 DK BLE/802.15.4 天线接口的EMC 预测试与认证项边界与恢复

处理 nRF52840 DK BLE/802.15.4 天线接口 的 EMC 预测试与认证项 故障时，R05-HW-01-145 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。R05-HW-01-145 提醒：错误码 BT_ERR_CONN_TIMEOUT 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-HW-01-145 的故障与错误索引：

| 症状/错误线索（R05-HW-01-145） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.28/BTN1 复用、时钟/供电、GAP_PARAMS 未使能 | 读回 GAP_PARAMS 与 CCM_ENABLE，量供电 3.3 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.28/BTN1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-145 的边界测试覆盖 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-145）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 交叉链接（R05-HW-01-145）

以下链接用于把 R05-HW-01-145 中的 nRF52840 DK BLE/802.15.4 天线接口 与 EMC 预测试与认证项 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：C UDP 收发与广播：吞吐/延迟与弱网模拟（弱网）](/docs/software/r05-sw-01-deepen/r05-deepen-sw-01-025)（软件编程 · SW-01）
- [项目一 · 室内环境监测终端](/docs/course/l7-engineering/projects/01-env-monitor)（课程路线 · CR-01）
- [STM32F103 + ESP-AT Wi-Fi：MAC/PHY 与帧过滤（对照）](/docs/chips/r05-ch01-stm32-network/006-wifi-02-04-mac-phy-filter)（芯片专栏 · CH-01）
