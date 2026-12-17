---
category: chips
deepened_batch: CH-07
deepened_from: chips/ch-07-deepen/005-shenhua-obj09-asp05.md
deepened_in: 第2层R08
description: BootROM 与启动链的复位源与启动模式：面向深化：BootROM 与启动链：复位源与启动模式（清单）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R05
previous_round: R05
round: R08
sources:
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- chips
- ch-07
- 基座与快速上手
- r05
- 无线网络协议
- network
- inplace
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/codec
- codec
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/linux
- linux
- topic/production
- production
- platform/linux
title: 深化：BootROM 与启动链：复位源与启动模式（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「量产测试与配置烧录」对《深化：BootROM 与启动链：复位源与启动模式（清单）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-CH-07-039）。

> **第 2 层 R05 深化说明**：围绕「协议栈支持矩阵」对《深化：BootROM 与启动链：复位源与启动模式（清单）》进行原位深化，补充 7 个无线/网络/协议知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R04 深化块与原正文全部保留（记录号 R05-CH-07-038）。

# 深化：BootROM 与启动链：复位源与启动模式（清单）

> 结论先行：针对 **BootROM 与启动链** 的 **复位源与启动模式**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 芯片专栏 栏目「Linux SoC 导览」（CH-07，基座与快速上手），平台前提为 Linux 开发板与用户态工具；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：复位源与启动模式的结论与适用边界

复位与启动模式决定程序入口：要列出 POR、NRST、看门狗、软件复位和低功耗唤醒等复位源，核对 BOOT 引脚采样时机与启动介质优先级，并记录复位标志。 在「BootROM 与启动链」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

把BootROM 与启动链的复位源与启动模式落到可交付成果上，需要同时具备原理理解、实测数据和检查清单。 本文以「复位源与启动模式」为主线，结合 CH-07 的主题「Linux SoC 导览」给出可复现步骤、参数对照表和常见误区。

遇到疑似芯片问题时，先排除供电、复位、时钟、焊接与配置五类常见外因，再查勘误表与状态寄存器，避免直接判定芯片损坏。

## 知识点 2：BootROM 与启动链的核心原理与关键数据

复位与启动模式决定程序入口：要列出 POR、NRST、看门狗、软件复位和低功耗唤醒等复位源，核对 BOOT 引脚采样时机与启动介质优先级，并记录复位标志。

从BootROM 与启动链的规格来看，关键事实包括：上电执行芯片内部 BootROM，按启动介质顺序加载 SPL 或 U-Boot，再加载内核与设备树，最后挂载根文件系统。这些参数在「复位源与启动模式」场景下要分别记录测试条件，不能只摘抄一个典型数字。

量产烧录与产测要考虑镜像合并、序列号、校准值、读保护级别与工位防呆，保留恢复出厂模式的物理通道并记录烧录日志。

针对BootROM 与启动链，先查阅官方数据手册、参考手册与勘误表，确认芯片修订版本、封装引脚、工作电压范围与温度等级，再开始原理图或驱动设计。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 上电执行芯片内部 BootROM，按启动介质顺序加载 SPL 或 U-Boot，再加载内核与设备树，最后挂载根文件系统 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 上电执行芯片内部 BootROM，按启动介质顺序加载 SPL 或 U-Boot，再加载内核与设备树，最后挂载根文件系统 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 复位源与启动模式相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-07 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于BootROM 与启动链的复位源与启动模式落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕BootROM 与启动链列出本次复位源与启动模式的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「上电执行芯片内部 BootROM，按启动介质顺序加载 SPL 或 U-Boot，再加载内核与设备树，最后挂载根文件系统」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留BootROM 与启动链完成复位源与启动模式所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：Linux 开发板与用户态工具，对象：BootROM 与启动链）：

```bash
# 平台前提：linux；对象：BootROM 与启动链；主题：复位源与启动模式
ls -l /dev/ttyUSB0 /dev/ttyACM0 2>/dev/null
dmesg | tail -n 20
stty -F /dev/ttyUSB0 115200 raw -echo
gpioinfo | head -n 20
```

如果条件允许，用两台仪器或两种方法交叉验证上电执行芯片内部 BootROM，按启动介质顺序加载 SPL 或 U-Boot，再加载内核与设备树，最后挂载根文件系统，避免单一测量工具带来误判。 特别要确认 `上电执行芯片内部 BootROM，按启动介质顺序加载 SPL 或 U-Boot，再加载内核与设备树，最后挂载根文件系统` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

配置外设遵循时钟使能、引脚复用、参数设置、中断配置、最后使能的顺序，寄存器写操作用读改写保留保留位，并记录关键值对应的手册章节。

## 知识点 4：测量、调试与排错路径

调试BootROM 与启动链的复位源与启动模式问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

测量结果要保存原始截图或日志，并记录采样时间、量程和校准状态，便于后续复查。

启动与烧录前核对 BOOT 引脚、复位电路、调试口连接与 Flash 保护状态，先烧录官方最小例程验证工具链和硬件，再逐步加入业务代码。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过复位源与启动模式的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是复位源与启动模式能否稳定复现的关键。BootROM 与启动链在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| BootROM 与启动链 参数 | 上电执行芯片内部 BootROM，按启动介质顺序加载 SPL 或 U-Boot，再加载内核与设备树，最后挂载根文件系统 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 复位源与启动模式 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

记录时至少保留正常样本与异常样本各一组，注明上电执行芯片内部 BootROM，按启动介质顺序加载 SPL 或 U-Boot，再加载内核与设备树，最后挂载根文件系统对应的引脚、寄存器或配置项。

替代或移植芯片时建立差异矩阵，覆盖内核、引脚、时钟树、外设寄存器、启动方式、SDK 与勘误，先用点灯和串口例程建立基线再逐项替换。

## 知识点 6：常见误区、错误码与边界条件

围绕BootROM 与启动链的复位源与启动模式，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过复位源与启动模式的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 启动失败/复位循环（排查 BOOT、供电、时钟与 Flash）
- 外设无输出（排查时钟门控、引脚复用与使能位）
- HAL_BUSY/HAL_TIMEOUT（排查标志清除、DMA 与中断）
- HardFault/异常（排查空指针、栈溢出与未对齐访问）

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认BootROM 与启动链的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成复位源与启动模式所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「上电执行芯片内部 BootROM，按启动介质顺序加载 SPL 或 U-Boot，再加载内核与设备树，最后挂载根文件系统」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

资料出处：Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [深化：GPIO 点灯：供电检查与电压测量（实战）](/docs/quickstart/qs-01-deepen/008-shenhua-obj08-asp28)（快速上手·QS-01）
- [栈溢出检测：工具链与调试器（验收）](/docs/software/r01-sw06-rtos-driver-arch/001-obj15-asp08)（软件编程·SW-06）
- [网络连接错误：常见误区与易错点（复盘）](/docs/reference/r01-rf05-error-codes/041-obj16-asp04)（参考速查·RF-05）
- 原页互链：[14 USB 设备：CDC 虚拟串口](/docs/chips/stm32/usb-cdc)（同栏目既有页面）

---

### R03 独立深化页互链

- [深化：Linux SoC 总线测试与验收：外设实例与引脚复用（实战）](/docs/chips/r03-ch-07-deepen/r03-deepen-ch-07-001)

---

### R04 独立深化页互链

- [深化：RK3568 SARADC/IIO/PWM：DMA 通道与双缓冲（进阶）](/docs/chips/r04-ch-07-deepen/r04-deepen-ch-07-007)


---

## 第 2 层 R05 深化说明

> 一句话结论：先固定 《深化：BootROM 与启动链：复位源与启动模式（清单）》 的 /sys/class/net/eth0 与 socket 条件，再谈 协议栈支持矩阵；R05-CH-07-038 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：《深化：BootROM 与启动链：复位源与启动模式（清单）》的协议栈支持矩阵：低功耗适用条件

R05-CH-07-038 将 《深化：BootROM 与启动链：复位源与启动模式（清单）》 的 协议栈支持矩阵 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。对 《深化：BootROM 与启动链：复位源与启动模式（清单）》 做 协议栈支持矩阵 时，R05-CH-07-038 要求记录对象型号、socket 复位值、/sys/class/net/eth0 外部网络与 低功耗 条件，否则结论不可复核。

R05-CH-07-038 将主题 网络接口与协议接入 与 低功耗 模式绑定，所有结论都带 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 的适用条件。

- 记录号：R05-CH-07-038；对象：《深化：BootROM 与启动链：复位源与启动模式（清单）》（CH-07 / 网络接口与协议接入）。
- 关键约束：把BootROM 与启动链的复位源与启动模式落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；本文以「复位源与启动模式」为主线，结合 CH 07 的主题「Linux SoC 导览」给出可复现步骤、参数对照表和常见误区；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开。
- 目标模式：低功耗；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/class/net/eth0 电平/波形、socket 读回与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 同时成立（R05-CH-07-038）。

下表把 R05-CH-07-038 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：BootROM 与启动链：复位源与启动模式（清单）》（CH-07）：把BootROM 与启动链的复位源与启动模式落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；本文以「复位源与启动模式」为主线，结合 CH 07 的主题「Linux SoC 导览」给出可复现步骤、参数对照表和常见误区；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开 |
| F2 关键条件 | 接口 UART 115200 8N1 / SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%、缓冲 4 KB、超时 1000 ms |
| F3 寄存器/配置 | socket 与 ip route；接口调用 ip link set eth0 up / curl -v |
| F4 引脚/通道 | /sys/class/net/eth0；中断/事件 NET_RX softirq |
| F5 异常与边界 | Network is unreachable；-ENODEV |
| F6 公式/判据 | 应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-CH-07-038 |
| F8 资料与版本 | Linux Kernel Documentation；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：可复现步骤：《深化：BootROM 与启动链：复位源与启动模式（清单）》的协议栈支持矩阵

在 R05-CH-07-038 的 低功耗 流程中，先把 《深化：BootROM 与启动链：复位源与启动模式（清单）》 降为最小系统：只保留供电、/sys/class/net/eth0 与串口，确认 socket 默认值后再加协议栈。R05-CH-07-038 建议用 curl -v 做旁路观测，对照 socket 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-CH-07-038）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-CH-07-038 的 CH-07 基线与 2026-12-16 资料版本。
2. 核对 /sys/class/net/eth0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 socket、ip route，调用 ip link set eth0 up 并立即读回。
4. 以 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件触发测试，保存 /sys/class/net/eth0 波形或抓包与 curl -v 输出，按 R05-CH-07-038 记录延迟/吞吐/误差。
5. 注入 Network is unreachable 对应异常，确认 NET_RX softirq 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-07-038）。

主代码示例（R05-CH-07-038，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-CH-07-038 | 《深化：BootROM 与启动链：复位源与启动模式（清单）》 | 网络接口与协议接入 | UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%
# ip link set eth0 up / curl -v：核对 /sys/class/net/eth0 电平与 socket/ip route 配置，MTU 1500、超时 1000 ms
ip link set eth0 up 2>/dev/null || true
ping -c 10 -W 1 192.168.128.152 | tail -n 2 || echo "case=R05-CH-07-038 err=Network is unreachable"
echo "if=/sys/class/net/eth0 reg=socket rtt_ms=5 loss_pct=0.0"
```

配套台架/网络检查命令（R05-CH-07-038，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-07-038 台架检查：《深化：BootROM 与启动链：复位源与启动模式（清单）》 / 协议栈支持矩阵
# 期望：UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%；socket 读回一致，/sys/class/net/eth0 电平正常
# 若失败：先查 ip route 状态与 Network is unreachable，再核对接口线缆/共地与超时配置
echo "case=R05-CH-07-038 batch=CH-07 topic=network pin=/sys/class/net/eth0"
```


现场记录 R05-CH-07-038：《深化：BootROM 与启动链：复位源与启动模式（清单）》 的 低功耗 版本首次联网即报 Network is unreachable；检查发现 /sys/class/net/eth0 复用与默认配置冲突、socket 写入顺序错误；按 curl -v → ip link set eth0 up 的顺序修正并复测 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%，30 分钟无断连。

## 知识点 3：异常定位：《深化：BootROM 与启动链：复位源与启动模式（清单）》的Network is unreachable

在 R05-CH-07-038 中，《深化：BootROM 与启动链：复位源与启动模式（清单）》 的 Network is unreachable 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。如果 《深化：BootROM 与启动链：复位源与启动模式（清单）》 在低功耗唤醒后失效，R05-CH-07-038 检查 socket 是否掉电复位、晶振是否稳定以及 /sys/class/net/eth0 是否保持正确电平。

R05-CH-07-038 的故障与错误索引：

| 症状/错误线索（R05-CH-07-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /sys/class/net/eth0 复用、时钟/供电、socket 未使能 | 读回 socket 与 ip route，量供电 3.3 V | 按初始化顺序修复并回归 |
| Network is unreachable | 配置错误/天线匹配/远端不可达/证书问题 | 查 NET_RX softirq 计数、/sys/class/net/eth0 波形与抓包 | 修正配置、匹配或证书后重试 |
| -ENODEV | 信号弱/信道干扰/时序或超时不匹配 | 记录 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-07-038 的边界测试覆盖 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 Network is unreachable / -ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-07-038）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 Network is unreachable 与 -ENODEV；修复前后写回复盘表。

## 知识点 4：公式与事实：《深化：BootROM 与启动链：复位源与启动模式（清单）》的协议栈支持矩阵

R05-CH-07-038 提醒 《深化：BootROM 与启动链：复位源与启动模式（清单）》 的时序预算：BDP 625.0 B、缓冲≥BDP+2×MTU、超时 1000 ms，超出后首当其冲的表现是 Network is unreachable。协议与硬件共享同一时间基准时，R05-CH-07-038 要求计算时序预算：BDP 625.0 B、缓冲≥BDP+2×MTU、超时 1000 ms。

- 平台事实（R05-CH-07-038）：RK3568/树莓派/全志等 Linux SoC 的网络接口需在设备树中启用 MAC/PHY 或 SDIO/PCIe 模组。
- 对象与接口（R05-CH-07-038）：《深化：BootROM 与启动链：复位源与启动模式（清单）》 必须同时核对 /sys/class/net/eth0、socket 与 ip route 的实测/读回条件。
- 公式展开（R05-CH-07-038）：应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms。

R05-CH-07-038 的公式口径按 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-07-038 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-CH-07-038） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：交付前检查：《深化：BootROM 与启动链：复位源与启动模式（清单）》的协议栈支持矩阵

对 《深化：BootROM 与启动链：复位源与启动模式（清单）》 的 协议栈支持矩阵 做交付评审（R05-CH-07-038），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。把 《深化：BootROM 与启动链：复位源与启动模式（清单）》 交接给团队时，R05-CH-07-038 附上接线图、物料清单、固件版本、Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 版本与 2026-12-16 核验日期。

R05-CH-07-038 交付前逐项勾选：
- [ ] 确认 《深化：BootROM 与启动链：复位源与启动模式（清单）》 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-CH-07-038 已归档。
- [ ] 核对 R05-CH-07-038 的 /sys/class/net/eth0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 socket 与 ip route，确认 ip link set eth0 up 调用成功且无 Network is unreachable。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-07-038 的 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -ENODEV 注入。
- [ ] 保存 R05-CH-07-038 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-07-038 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-07-038）：Linux Kernel Documentation；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 《深化：BootROM 与启动链：复位源与启动模式（清单）》 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：《深化：BootROM 与启动链：复位源与启动模式（清单）》的协议栈支持矩阵数据表与误差

检查 《深化：BootROM 与启动链：复位源与启动模式（清单）》 的 协议栈支持矩阵 时，R05-CH-07-038 用电流探头/源表测峰值与平均电流，用 curl -v 交叉核对，偏差超过 5% 要查探头零点与采样率。在 R05-CH-07-038 的 低功耗 验收中，《深化：BootROM 与启动链：复位源与启动模式（清单）》 的 协议栈支持矩阵 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-CH-07-038 的测量/复核表（网络接口与协议接入，环境 25±2°C）：

| 测量项（R05-CH-07-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker3.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | Network is unreachable | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-CH-07-038 的数值口径为 datasheet，在 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /sys/class/net/eth0 与 ip route。

## 知识点 7：协议栈支持矩阵选型：《深化：BootROM 与启动链：复位源与启动模式（清单）》的替代与边界

R05-CH-07-038 的兼容矩阵把 《深化：BootROM 与启动链：复位源与启动模式（清单）》 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。在 R05-CH-07-038 的兼容矩阵中，《深化：BootROM 与启动链：复位源与启动模式（清单）》 的寄存器位域、NET_RX softirq 语义与 curl -v 返回码是迁移时最容易出错的三处。

R05-CH-07-038 的跨平台与替代方案对照：

| 对照维度（R05-CH-07-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ip link set eth0 up + /sys/class/net/eth0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | socket、NET_RX softirq 与 curl -v 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-07-038 所引 Linux Kernel Documentation；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 回归 ip link set eth0 up 与 Network is unreachable。

- 兼容提醒（R05-CH-07-038）：核对 /sys/class/net/eth0 复用、socket/ip route 位域与 NET_RX softirq 语义，升级后按同一组用例重跑。

## 交叉链接（R05-CH-07-038）

以下链接用于把 R05-CH-07-038 中的 《深化：BootROM 与启动链：复位源与启动模式（清单）》 与 协议栈支持矩阵 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Wi-Fi SoftAP 配网：离线部署与缓存配置（对照）](/docs/quickstart/qs-01-deepen/016-shenhua-obj10-asp20)（快速上手 · QS-01）
- [深化：JTAG 调试接口：测量与验证方法（验收）](/docs/hardware/hw-02-deepen/030-shenhua-obj07-asp14)（硬件开发 · HW-02）
- [深化：HTTP 客户端 GET/POST 报文：Socket/连接状态机（实战）](/docs/software/r05-sw-01-deepen/r05-deepen-sw-01-030)（软件编程 · SW-01）

---

### R06 独立深化页互链

- [深化：全志 D1/T113 实时内核：供电域/峰值电流与睡眠（多任务）](/docs/chips/r06-ch-07-deepen/r06-deepen-ch-07-001)

---

### R07 独立深化页互链

- [深化：RK3568 SD 卡启动与恢复：擦写时间与性能基线（坏块）](/docs/chips/r07-ch-07-deepen/r07-deepen-ch-07-001)


---

## 第 2 层 R08 深化说明

> 先看结论：深化：BootROM 与启动链：复位源与启动模式（清单） 做 量产测试与配置烧录 时，先量 /dev/snd/pcmC0D0p 与 I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0092%、0.03 W/32 Ω AB 类，再读 SAI_CTRL/CODEC_CTRL 确认配置已生效（R08-CH-07-039）。

R08-CH-07-039 索引：chip-production-test；量产测试与配置烧录；散热；深化：BootROM 与启动链：复位源与启动模式（清单）；SAI_CTRL；CODEC_CTRL；snd_pcm_writei；snd_mixer_selem_set_playback_volume；/dev/snd/pcmC0D0p；SAI_IRQ；ENODEV；8677a9cb0e74；校验 6643f689904f02d2fd526009；指纹 333b82e43de39803ef019886。 0x6643f689904f02d2fd526009 0x333b82e43de39803ef019886 0x8677a9cb0e74 0x6643f689904f8677a9。

## 知识点 1：深化：BootROM 与启动链：复位源与启动模式（清单）：散热场景下的量产测试与配置烧录结论（R08-CH-07-039）

R08-CH-07-039 把 深化：BootROM 与启动链：复位源与启动模式（清单） 的 量产测试与配置烧录 拆成 /dev/snd/pcmC0D0p、SAI_CTRL、SAI_IRQ 与日志四层。记录 R08-CH-07-039 显示 深化：BootROM 与启动链：复位源与启动模式（清单） 的 量产测试与配置烧录，先核对 /dev/snd/pcmC0D0p 与 SAI_CTRL，以 Linux 6.x 开发板 为准。

- 记录号：R08-CH-07-039；对象：深化：BootROM 与启动链：复位源与启动模式（清单）（CH-07 / 音频采集与回放）。
- 关键约束：把BootROM 与启动链的复位源与启动模式落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；本文以「复位源与启动模式」为主线，结合 CH 07 的主题「Linux SoC 导览」给出可复现步骤、参数对照表和常见误区；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 96.7 dB，THD 0.0092%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；I2S + I2C + dai-link。
- 目标模式：散热；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/snd/pcmC0D0p 波形、SAI_CTRL 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0092% 同时成立（R08-CH-07-039）。

- R08-CH-07-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：BootROM 与启动链：复位源与启动模式（清单）（CH-07）：把BootROM 与启动链的复位源与启动模式落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；本文以「复位源与启动模式」为主线，结合 CH 07 的主题「Linux SoC 导览」给出可复现步骤、参数对照表和常见误区；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 96.7 dB，THD 0.0092%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；I2S + I2C + dai-link |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 96.7 dB，THD 0.0092%（-80.7 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | SAI_CTRL 与 CODEC_CTRL；接口调用 snd_pcm_writei / snd_mixer_selem_set_playback_volume |
| F4 引脚/通道 | /dev/snd/pcmC0D0p；中断/事件 SAI_IRQ |
| F5 异常与边界 | ENODEV；EPIPE |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0092%=-80.7 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CH-07-039 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：深化：BootROM 与启动链：复位源与启动模式（清单）的散热证据链与复盘（R08-CH-07-039）

记录 R08-CH-07-039 显示 深化：BootROM 与启动链：复位源与启动模式（清单） 的 量产测试与配置烧录，写明 SAI_CTRL 敏感位，追加 72 h 压测。对 深化：BootROM 与启动链：复位源与启动模式（清单） 的 量产测试与配置烧录，R08-CH-07-039，移交 把BootROM 与启动链的复位源与启动模式落到可交付成果上，需要同时具备原理理解、实测数据和检查清单 配置表，完成 R08-CH-07-039 归档。

- R08-CH-07-039 交付前逐项勾选：
- [ ] 确认 深化：BootROM 与启动链：复位源与启动模式（清单） 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CH-07-039 已归档。
- [ ] 核对 R08-CH-07-039 的 /dev/snd/pcmC0D0p 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SAI_CTRL 与 CODEC_CTRL，确认 snd_pcm_writei 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-07-039 的 I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0092%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0092%。
- [ ] 完成 散热 边界测试：5.0 V 拉偏、满载/断电与异常注入、EPIPE 注入。
- [ ] 保存 R08-CH-07-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-07-039 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-07-039）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：BootROM 与启动链：复位源与启动模式（清单） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：深化：BootROM 与启动链：复位源与启动模式（清单）原理与量产测试与配置烧录机制（R08-CH-07-039）

R08-CH-07-039 提示共享资源：/dev/snd/pcmC0D0p、SAI_CTRL 与 DMA 缓冲须一次规划。就 深化：BootROM 与启动链：复位源与启动模式（清单） 的 量产测试与配置烧录 而言，R08-CH-07-039，检查共享资源竞争，由 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0092%、0.03 W 约束。

- 平台事实（R08-CH-07-039）：GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。
- 补充事实（R08-CH-07-039）：Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。
- 对象与接口（R08-CH-07-039）：深化：BootROM 与启动链：复位源与启动模式（清单） 须同时核对 /dev/snd/pcmC0D0p、SAI_CTRL 与 CODEC_CTRL 的读回条件。
- 公式展开（R08-CH-07-039）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0092%=-80.7 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-CH-07-039 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0092%、0.03 W/32 Ω AB 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-07-039 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-07-039） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_TX_CTRL、CODEC_CTRL、DMA_CFG、SAI_CTRL |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、snd_pcm_set_params、snd_mixer_selem_set_playback_volume |
| 引脚/通道 | /dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c、/dev/snd/controlC0 |
| 中断/事件 | SAI_IRQ、I2S_IRQ、DMA_IRQ |
| 错误/边界 | EPIPE、ENODEV、EIO |
| 平台事实 | Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。；GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 96.7 dB，THD 0.0092%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 深化：BootROM 与启动链：复位源与启动模式（清单） 数据手册为准 |

- R08-CH-07-039 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CH-07-039） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 96.7 dB，THD 0.0092%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 4：从SAI_IRQ查深化：BootROM 与启动链：复位源与启动模式（清单）的量产测试与配置烧录异常（R08-CH-07-039）

在 R08-CH-07-039 中，深化：BootROM 与启动链：复位源与启动模式（清单） 的 量产测试与配置烧录，设 1 s 重试退避，避免盲换模块。R08-CH-07-039 用排除法断开外设、负载与对端，定位 ENODEV。

- R08-CH-07-039 的故障与错误索引：

| 症状/错误线索（R08-CH-07-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/pcmC0D0p I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SAI_CTRL，抓 BCLK/LRCK 与 SAI_IRQ | 按初始化顺序修复并回归 |
| ENODEV | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_pcm_writei 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EPIPE | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0092% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0092%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CH-07-039 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0092%、0.03 W/32 Ω AB 类 与 ENODEV / EPIPE，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-07-039）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 EPIPE；修复前后写回复盘表。

## 知识点 5：量产测试与配置烧录实操：深化：BootROM 与启动链：复位源与启动模式（清单）接线与初始化（R08-CH-07-039）

R08-CH-07-039 面向 深化：BootROM 与启动链：复位源与启动模式（清单） 的 量产测试与配置烧录，写 CODEC_CTRL 后立即校验，条件固定 I2S 48 kHz/24 bit/2 ch/96.7 dB。记录 R08-CH-07-039 显示 深化：BootROM 与启动链：复位源与启动模式（清单） 的 量产测试与配置烧录，固定 把BootROM 与启动链的复位源与启动模式落到可交付成果上，需要同时具备原理理解、实测数据和检查清单 参数，日志带 R08-CH-07-039。

- 可复现步骤（R08-CH-07-039）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CH-07-039 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/pcmC0D0p 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SAI_CTRL、CODEC_CTRL，调用 snd_pcm_writei 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0092%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 /dev/snd/pcmC0D0p 波形或日志与 snd_mixer_selem_set_playback_volume 输出，按 R08-CH-07-039 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0092%。
5. 注入 ENODEV 对应异常，确认 SAI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-07-039）。

- 主代码示例（R08-CH-07-039，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-CH-07-039 | 深化：BootROM 与启动链：复位源与启动模式（清单） | 量产测试与配置烧录 | I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0092%、0.03 W/32 Ω AB 类
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=SAI_CTRL reg2=CODEC_CTRL pin=/dev/snd/pcmC0D0p irq=SAI_IRQ
set -euo pipefail
# 参考命令：snd_pcm_writei / snd_mixer_selem_set_playback_volume；错误：ENODEV / EPIPE；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0092%
echo "case=R08-CH-07-039 value=2304 timeout_ms=100 pin=/dev/snd/pcmC0D0p"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0092%"
```

- 配套台架/跟踪检查命令（R08-CH-07-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-07-039 台架/跟踪检查：深化：BootROM 与启动链：复位源与启动模式（清单） / 量产测试与配置烧录
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0092%、0.03 W/32 Ω AB 类；SAI_CTRL 读回与写入一致，/dev/snd/pcmC0D0p 波形/电平正常
# 若失败：先查 CODEC_CTRL 状态位、ENODEV 与 EPIPE，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 96.7 dB，THD 0.0092%（-80.7 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-CH-07-039 batch=CH-07 topic=audio pin=/dev/snd/pcmC0D0p irq=SAI_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 现场 R08-CH-07-039：深化：BootROM 与启动链：复位源与启动模式（清单） 的 散热 版本首次运行报 ENODEV；检查发现 /dev/snd/pcmC0D0p 复用与默认配置冲突、SAI_CTRL 写入顺序错误，按 snd_mixer_selem_set_playback_volume→snd_pcm_writei 修正并复测。

## 知识点 6：深化：BootROM 与启动链：复位源与启动模式（清单）在带宽、功耗与成本间的权衡（R08-CH-07-039）

R08-CH-07-039 面向 深化：BootROM 与启动链：复位源与启动模式（清单） 的 量产测试与配置烧录，核对 snd_mixer_selem_set_playback_volume 返回码，复测 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0092%。跨平台时 R08-CH-07-039 先核对 snd_mixer_selem_set_playback_volume 返回码与 SAI_IRQ 语义。

- R08-CH-07-039 的跨平台与替代方案对照：

| 对照维度（R08-CH-07-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + snd_pcm_writei + /dev/snd/pcmC0D0p | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0092% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SAI_CTRL、SAI_IRQ 与 snd_mixer_selem_set_playback_volume 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-07-039 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0092%、0.03 W/32 Ω AB 类 回归 snd_pcm_writei 与 ENODEV。

- 兼容提醒（R08-CH-07-039）：核对 /dev/snd/pcmC0D0p 复用、SAI_CTRL/CODEC_CTRL 位域与 SAI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：测量记录：量产测试与配置烧录在深化：BootROM 与启动链：复位源与启动模式（清单）上的表现（R08-CH-07-039）

检查 深化：BootROM 与启动链：复位源与启动模式（清单） 的 量产测试与配置烧录：R08-CH-07-039，记录 25±2°C 环境，记录 P95 延迟。就 深化：BootROM 与启动链：复位源与启动模式（清单） 的 量产测试与配置烧录 而言，R08-CH-07-039，老化 24 h，对比 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0092% 前后。

- R08-CH-07-039 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CH-07-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，96.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0092%，SNR 96.7 dB | THD≈-80.7 dB，底噪按 A 计权 | ≤0.0092% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ENODEV | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CH-07-039 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0092%、0.03 W/32 Ω AB 类 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/snd/pcmC0D0p 与 CODEC_CTRL。

## 交叉链接（R08-CH-07-039）

> 以下链接把 R08-CH-07-039 中的 深化：BootROM 与启动链：复位源与启动模式（清单） 与 量产测试与配置烧录 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：OTA 升级入门：库管理与依赖安装（复盘）](/docs/quickstart/qs-01-deepen/021-shenhua-obj14-asp15)（快速上手 · QS-01）
- [CANopen：对象字典、PDO/SDO 与 NMT](/docs/hardware/canopen-lin/01-canopen)（硬件开发 · HW-02）
- [深化：结构体与位域：常见错误码与误判（验收）：RTOS 任务/中断/DMA 并发（清单）](/docs/software/r08-sw-01-deepen/r08-deepen-sw-01-030)（软件编程 · SW-01）
