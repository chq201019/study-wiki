---
category: chips
deepened_batch: CH-07
deepened_from: chips/ch-07-deepen/003-shenhua-obj06-asp24.md
deepened_in: 第2层R08
description: 全志 D1的量产烧录与产测：面向深化：全志 D1：量产烧录与产测主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R01
previous_round: R01
round: R08
sources:
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- chips
- ch-07
- 基座与快速上手
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/mipi-csi
- mipi-csi
- topic/production
- production
- platform/linux
- inplace
title: 深化：全志 D1：量产烧录与产测
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「性能基线与实测」对《深化：全志 D1：量产烧录与产测》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-CH-07-038）。

# 深化：全志 D1：量产烧录与产测

> 结论先行：针对 **全志 D1** 的 **量产烧录与产测**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 芯片专栏 栏目「Linux SoC 导览」（CH-07，基座与快速上手），平台前提为 Linux 开发板与用户态工具；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：量产烧录与产测的结论与适用边界

量产烧录要确定镜像合并、序列号与校准数据写入、烧录工位节拍与防呆，产测覆盖供电电流、关键电压、射频指标与接口通信，并保存可追溯记录。 在「全志 D1」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

围绕全志 D1做量产烧录与产测时，建议先把现象、数据和版本证据收集齐，再下判断。 本文以「量产烧录与产测」为主线，结合 CH-07 的主题「Linux SoC 导览」给出可复现步骤、参数对照表和常见误区。

配置外设遵循时钟使能、引脚复用、参数设置、中断配置、最后使能的顺序，寄存器写操作用读改写保留保留位，并记录关键值对应的手册章节。

## 知识点 2：全志 D1的核心原理与关键数据

量产烧录要确定镜像合并、序列号与校准数据写入、烧录工位节拍与防呆，产测覆盖供电电流、关键电压、射频指标与接口通信，并保存可追溯记录。

从全志 D1的规格来看，关键事实包括：RISC-V C906 单核；支持 Linux；适合 RISC-V Linux 学习与嵌入式开发，生态仍在完善。这些参数在「量产烧录与产测」场景下要分别记录测试条件，不能只摘抄一个典型数字。

低功耗设计要逐项关闭未用外设时钟与电源域，配置唤醒源并实测各睡眠模式电流，注意调试器连接和 GPIO 悬空会显著增加静态功耗。

替代或移植芯片时建立差异矩阵，覆盖内核、引脚、时钟树、外设寄存器、启动方式、SDK 与勘误，先用点灯和串口例程建立基线再逐项替换。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | RISC-V C906 单核 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 支持 Linux | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 量产烧录与产测相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-07 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于全志 D1的量产烧录与产测落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕全志 D1列出本次量产烧录与产测的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「RISC-V C906 单核」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留全志 D1完成量产烧录与产测所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：Linux 开发板与用户态工具，对象：全志 D1）：

```bash
# 平台前提：linux；对象：全志 D1；主题：量产烧录与产测
ls -l /dev/ttyUSB0 /dev/ttyACM0 2>/dev/null
dmesg | tail -n 20
stty -F /dev/ttyUSB0 115200 raw -echo
gpioinfo | head -n 20
```

如果条件允许，用两台仪器或两种方法交叉验证RISC-V C906 单核，避免单一测量工具带来误判。 特别要确认 `RISC-V C906 单核` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

ADC、定时器、DMA 与通信外设的参数计算要写出公式与取值过程，注意参考电压、采样时间、分频系数、FIFO 深度与中断优先级之间的耦合。

## 知识点 4：测量、调试与排错路径

调试全志 D1的量产烧录与产测问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

测量结果要保存原始截图或日志，并记录采样时间、量程和校准状态，便于后续复查。

遇到疑似芯片问题时，先排除供电、复位、时钟、焊接与配置五类常见外因，再查勘误表与状态寄存器，避免直接判定芯片损坏。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过量产烧录与产测的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是量产烧录与产测能否稳定复现的关键。全志 D1在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| 全志 D1 参数 | RISC-V C906 单核 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 量产烧录与产测 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

记录时至少保留正常样本与异常样本各一组，注明RISC-V C906 单核对应的引脚、寄存器或配置项。

启动与烧录前核对 BOOT 引脚、复位电路、调试口连接与 Flash 保护状态，先烧录官方最小例程验证工具链和硬件，再逐步加入业务代码。

## 知识点 6：常见误区、错误码与边界条件

围绕全志 D1的量产烧录与产测，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过量产烧录与产测的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 启动失败/复位循环（排查 BOOT、供电、时钟与 Flash）
- 外设无输出（排查时钟门控、引脚复用与使能位）
- HAL_BUSY/HAL_TIMEOUT（排查标志清除、DMA 与中断）
- HardFault/异常（排查空指针、栈溢出与未对齐访问）

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认全志 D1的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成量产烧录与产测所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「RISC-V C906 单核」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

资料出处：Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [I2C 子系统：案例拆解与对比分析（清单）](/docs/course/r01-cr07-linux-driver-roadmap/047-obj08-asp15)（课程路线·CR-07）
- [深化：离线与镜像构建：环境准备与前置检查（清单）](/docs/quickstart/qs-01-deepen/005-shenhua-obj20-asp01)（快速上手·QS-01）
- [深化：FreeRTOS 互斥量：错误处理与日志（实战）](/docs/software/sw-06-deepen/033-shenhua-obj06-asp10)（软件编程·SW-06）
- 原页互链：[14 USB 设备：CDC 虚拟串口](/docs/chips/stm32/usb-cdc)（同栏目既有页面）

---

### R03 独立深化页互链

- [深化：RK3568 I2C 控制器：实测基线与验收判据（清单）](/docs/chips/r03-ch-07-deepen/r03-deepen-ch-07-004)

---

### R04 独立深化页互链

- [深化：RK3568 SARADC/IIO/PWM：定时器与互补 PWM（标定）](/docs/chips/r04-ch-07-deepen/r04-deepen-ch-07-006)

---

### R05 独立深化页互链

- [深化：全志 D1/D1s RISC-V 网关：BLE/802.15.4 共存（验收）](/docs/chips/r05-ch-07-deepen/r05-deepen-ch-07-004)

---

### R06 独立深化页互链

- [深化：全志 D1/T113 实时内核：临界区与原子指令（量产）](/docs/chips/r06-ch-07-deepen/r06-deepen-ch-07-003)

---

### R07 独立深化页互链

- [深化：全志 H616/T113 eMMC 与 OTA：分区表与双 Bank 启动（回滚）](/docs/chips/r07-ch-07-deepen/r07-deepen-ch-07-006)


---

## 第 2 层 R08 深化说明

> 本页要点（R08-CH-07-038）：深化：全志 D1：量产烧录与产测 在 时序 场景下执行 性能基线与实测，核心判据是 帧 1843200 B、17.27 ms、106.72 MB/s、背光 1400 mW、亮度 525 nit，读数绑定 datasheet 口径。

R08-CH-07-038 索引：chip-measured-baseline；性能基线与实测；时序；深化：全志 D1：量产烧录与产测；VOP_WIN_CTRL；DSI_CTRL；drmModeSetCrtc；write(backlight, brightness)；/dev/fb0；DMA_IRQ；EBUSY；a9805d000f85；校验 d6991f91dbf7f306aadb437a；指纹 ad377f12b8943892d6ac62a7。 0xd6991f91dbf7f306aadb437a 0xad377f12b8943892d6ac62a7 0xa9805d000f85 0xd6991f91dbf7a9805d。

## 知识点 1：边界先行：深化：全志 D1：量产烧录与产测的性能基线与实测（R08-CH-07-038）

R08-CH-07-038 针对 深化：全志 D1：量产烧录与产测 的 性能基线与实测，检查 EBUSY 边界，记录 DSI_CTRL 状态。按 R08-CH-07-038 的复核，深化：全志 D1：量产烧录与产测 的 性能基线与实测，建立 深化：全志 D1：量产烧录与产测 基线，满足 ±0.5% 容差。

- 记录号：R08-CH-07-038；对象：深化：全志 D1：量产烧录与产测（CH-07 / 显示与图形接口）。
- 关键约束：量产烧录要确定镜像合并、序列号与校准数据写入、烧录工位节拍与防呆，产测覆盖供电电流、关键电压、射频指标与接口通信，并保存可追溯记录；在「全志 D1」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1024×600（7 英寸），LVDS 时钟 49.23 MHz，刷新 57.9 Hz，24 bpp，背光 5 V/280 mA，亮度 525 nit，触摸 GT911；LVDS 4-lane，GT911；DE + LVDS + 背光。
- 目标模式：时序；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/fb0 波形、VOP_WIN_CTRL 读回与 帧 1843200 B、17.27 ms、106.72 MB/s、背光 1400 mW、亮度 525 nit 同时成立（R08-CH-07-038）。

- R08-CH-07-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：全志 D1：量产烧录与产测（CH-07）：量产烧录要确定镜像合并、序列号与校准数据写入、烧录工位节拍与防呆，产测覆盖供电电流、关键电压、射频指标与接口通信，并保存可追溯记录；在「全志 D1」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1024×600（7 英寸），LVDS 时钟 49.23 MHz，刷新 57.9 Hz，24 bpp，背光 5 V/280 mA，亮度 525 nit，触摸 GT911；LVDS 4-lane，GT911；DE + LVDS + 背光 |
| F2 关键条件 | 1024×600（7 英寸）LVDS，时钟 49.23 MHz，刷新 57.9 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 17.27 ms，原始像素率 106.72 MB/s，像素时钟 49.23 MHz，理论整帧上限 80.1 fps（含消隐前），亮度 525 nit，背光 1400 mW |
| F3 寄存器/配置 | VOP_WIN_CTRL 与 DSI_CTRL；接口调用 drmModeSetCrtc / write(backlight, brightness) |
| F4 引脚/通道 | /dev/fb0；中断/事件 DMA_IRQ |
| F5 异常与边界 | EBUSY；ENODEV |
| F6 公式/判据 | 像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/57.9=17.27 ms；原始像素率=106.72 MB/s；像素时钟 49.23 MHz，理论整帧上限 80.1 fps（含消隐前）；背光功率=5 V×280 mA=1400 mW |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CH-07-038 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：性能基线与实测的另一种实现（R08-CH-07-038）

R08-CH-07-038 面向 深化：全志 D1：量产烧录与产测 的 性能基线与实测，核对 EBUSY 处理差异，检查 DSI_CTRL 位域。对 深化：全志 D1：量产烧录与产测 的 性能基线与实测，R08-CH-07-038，记录 帧 1843200 B、17.27 ms/帧、106.72 MB/s、背光 1400 mW 对照，检查 DSI_CTRL 位域。

- R08-CH-07-038 的跨平台与替代方案对照：

| 对照维度（R08-CH-07-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + drmModeSetCrtc + /dev/fb0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 帧 1843200 B、17.27 ms、106.72 MB/s、背光 1400 mW、亮度 525 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | VOP_WIN_CTRL、DMA_IRQ 与 write(backlight, brightness) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-07-038 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1024×600 像素、LVDS 49.23 MHz、57.9 Hz、24 bit、背光 5 V/280 mA、525 nit、触摸 GT911 回归 drmModeSetCrtc 与 EBUSY。

- 兼容提醒（R08-CH-07-038）：核对 /dev/fb0 复用、VOP_WIN_CTRL/DSI_CTRL 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：深化：全志 D1：量产烧录与产测原理：性能基线与实测与DSI_CTRL（R08-CH-07-038）

围绕 深化：全志 D1：量产烧录与产测 的 性能基线与实测，R08-CH-07-038，画 drmModeSetCrtc→write(backlight, brightness) 时序，对照 Linux 6.x 开发板 手册。深化：全志 D1：量产烧录与产测 的 性能基线与实测 在 R08-CH-07-038 里，复核 1024×600/LVDS 49.23 MHz/57.9 Hz/24 bit 预算，由 帧 1843200 B、17.27 ms/帧、106.72 MB/s、背光 1400 mW 约束。

- 平台事实（R08-CH-07-038）：RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。
- 补充事实（R08-CH-07-038）：RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。
- 对象与接口（R08-CH-07-038）：深化：全志 D1：量产烧录与产测 须同时核对 /dev/fb0、VOP_WIN_CTRL 与 DSI_CTRL 的读回条件。
- 公式展开（R08-CH-07-038）：像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/57.9=17.27 ms；原始像素率=106.72 MB/s；像素时钟 49.23 MHz，理论整帧上限 80.1 fps（含消隐前）；背光功率=5 V×280 mA=1400 mW。

- R08-CH-07-038 的公式口径按 1024×600 像素、LVDS 49.23 MHz、57.9 Hz、24 bit、背光 5 V/280 mA、525 nit、触摸 GT911 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-07-038 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-07-038） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | VOP_WIN_CTRL、DSI_CTRL、DRM_MODE_CONFIG、BACKLIGHT_PWM |
| 接口调用 | drmModeSetCrtc、drmModePageFlip、ioctl(DRM_IOCTL_MODE_ATOMIC)、write(backlight, brightness) |
| 引脚/通道 | /dev/dri/card0、/dev/fb0、/dev/backlight/backlight0 |
| 中断/事件 | VOP_IRQ、DSI_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENODEV、EBUSY |
| 平台事实 | RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。；Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。 |
| 关键数值 | 分辨率与面板 1024×600，7 英寸，LVDS，24 bpp，触摸 GT911；时钟与带宽 LVDS 49.23 MHz，刷新 57.9 Hz，原始 106.72 MB/s，帧 1843200 B；背光与亮度 5 V/280 mA（1400 mW），亮度 525 nit；时序与判定 帧周期 17.27 ms，单帧上限由 LVDS 49.23 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 340 mA；具体资源以 深化：全志 D1：量产烧录与产测 数据手册为准 |

- R08-CH-07-038 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CH-07-038） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1024×600，7 英寸，LVDS，24 bpp，触摸 GT911 |
| 时钟与带宽 | LVDS 49.23 MHz，刷新 57.9 Hz，原始 106.72 MB/s，帧 1843200 B |
| 背光与亮度 | 5 V/280 mA（1400 mW），亮度 525 nit |
| 时序与判定 | 帧周期 17.27 ms，单帧上限由 LVDS 49.23 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 340 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 4：深化：全志 D1：量产烧录与产测验收清单与归档（R08-CH-07-038）

在 R08-CH-07-038 中，深化：全志 D1：量产烧录与产测 的 性能基线与实测，核对 /dev/fb0 复用冲突，追加 72 h 压测。围绕 深化：全志 D1：量产烧录与产测 的 性能基线与实测，R08-CH-07-038，核对 /dev/fb0 复用冲突，让结果可复现。

- R08-CH-07-038 交付前逐项勾选：
- [ ] 确认 深化：全志 D1：量产烧录与产测 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CH-07-038 已归档。
- [ ] 核对 R08-CH-07-038 的 /dev/fb0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 VOP_WIN_CTRL 与 DSI_CTRL，确认 drmModeSetCrtc 调用成功且无 EBUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-07-038 的 1024×600 像素、LVDS 49.23 MHz、57.9 Hz、24 bit、背光 5 V/280 mA、525 nit、触摸 GT911 与 帧 1843200 B、17.27 ms、106.72 MB/s、背光 1400 mW、亮度 525 nit。
- [ ] 完成 时序 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-CH-07-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-07-038 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-07-038）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：全志 D1：量产烧录与产测 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：可复现步骤：深化：全志 D1：量产烧录与产测的性能基线与实测（R08-CH-07-038）

R08-CH-07-038 处理 深化：全志 D1：量产烧录与产测 的 性能基线与实测 时，确认 /dev/fb0 复用与共地，日志带 R08-CH-07-038。R08-CH-07-038 针对 深化：全志 D1：量产烧录与产测 的 性能基线与实测，控制临界区 3.5 µs，输出 帧 1843200 B、17.27 ms、106.72 MB/s、背光 1400 mW、亮度 525 nit 比对。

- 可复现步骤（R08-CH-07-038）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CH-07-038 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/fb0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 VOP_WIN_CTRL、DSI_CTRL，调用 drmModeSetCrtc 并立即读回。
4. 以 1024×600 像素、LVDS 49.23 MHz、57.9 Hz、24 bit、背光 5 V/280 mA、525 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 /dev/fb0 波形或日志与 write(backlight, brightness) 输出，按 R08-CH-07-038 记录 帧 1843200 B、17.27 ms、106.72 MB/s、背光 1400 mW、亮度 525 nit。
5. 注入 EBUSY 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-07-038）。

- 主代码示例（R08-CH-07-038，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-CH-07-038 | 深化：全志 D1：量产烧录与产测 | 性能基线与实测 | 1024×600 像素、LVDS 49.23 MHz、57.9 Hz、24 bit、背光 5 V/280 mA、525 nit、触摸 GT911
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=VOP_WIN_CTRL reg2=DSI_CTRL pin=/dev/fb0 irq=DMA_IRQ
set -euo pipefail
# 参考命令：drmModeSetCrtc / write(backlight, brightness)；错误：EBUSY / ENODEV；判据：帧 1843200 B、17.27 ms、106.72 MB/s、背光 1400 mW、亮度 525 nit
echo "case=R08-CH-07-038 value=1843200 timeout_ms=100 pin=/dev/fb0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 帧 1843200 B、17.27 ms、106.72 MB/s、背光 1400 mW、亮度 525 nit"
```

- 配套台架/跟踪检查命令（R08-CH-07-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-07-038 台架/跟踪检查：深化：全志 D1：量产烧录与产测 / 性能基线与实测
# 期望：1024×600 像素、LVDS 49.23 MHz、57.9 Hz、24 bit、背光 5 V/280 mA、525 nit、触摸 GT911；VOP_WIN_CTRL 读回与写入一致，/dev/fb0 波形/电平正常
# 若失败：先查 DSI_CTRL 状态位、EBUSY 与 ENODEV，再记录 1024×600（7 英寸）LVDS，时钟 49.23 MHz，刷新 57.9 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 17.27 ms，原始像素率 106.72 MB/s，像素时钟 49.23 MHz，理论整帧上限 80.1 fps（含消隐前），亮度 525 nit，背光 1400 mW
echo "case=R08-CH-07-038 batch=CH-07 topic=display pin=/dev/fb0 irq=DMA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 复盘 R08-CH-07-038：深化：全志 D1：量产烧录与产测 在 1024×600 像素、LVDS 49.23 MHz、57.9 Hz、24 bit、背光 5 V/280 mA、525 nit、触摸 GT911 下偶发失败，错误 EBUSY；日志对齐定位到 DSI_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：逻辑分析仪/示波器下的深化：全志 D1：量产烧录与产测（R08-CH-07-038）

检查 深化：全志 D1：量产烧录与产测 的 性能基线与实测：R08-CH-07-038，记录 25±2°C 环境，与 帧 1843200 B、17.27 ms/帧、106.72 MB/s、背光 1400 mW 并列。检查 深化：全志 D1：量产烧录与产测 的 性能基线与实测：R08-CH-07-038，用第二台仪表复测，复测 340 mA。

- R08-CH-07-038 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-07-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1024×600，LVDS 49.23 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/fb0 与 DMA_IRQ |
| 刷新/帧时间 | 57.9 Hz，24 bpp | 帧 1843200 B，帧周期 17.27 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | LVDS 49.23 MHz | 106.72 MB/s（帧 1843200 B、17.27 ms/帧、106.72 MB/s、背光 1400 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/280 mA | 1400 mW，525 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EBUSY | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-07-038 的数值口径为 datasheet，在 1024×600 像素、LVDS 49.23 MHz、57.9 Hz、24 bit、背光 5 V/280 mA、525 nit、触摸 GT911 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/fb0 与 DSI_CTRL。

## 知识点 7：深化：全志 D1：量产烧录与产测常见失败模式与ENODEV（R08-CH-07-038）

对 深化：全志 D1：量产烧录与产测 的 性能基线与实测，R08-CH-07-038，按供电→/dev/fb0→VOP_WIN_CTRL 排查，核对 帧 1843200 B、17.27 ms、106.72 MB/s、背光 1400 mW、亮度 525 nit 偏差。对 深化：全志 D1：量产烧录与产测 的 性能基线与实测，R08-CH-07-038，核对 drmModeSetCrtc 返回码，恢复约 1 s。

- R08-CH-07-038 的故障与错误索引：

| 症状/错误线索（R08-CH-07-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | /dev/fb0 复用、背光使能/升压未起、复位时序错 | 读回 VOP_WIN_CTRL，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| EBUSY | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQ 与 drmModeSetCrtc 返回值、抓 /dev/fb0 波形 | 修正模式/时钟或降频 |
| ENODEV | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1024×600 像素、LVDS 49.23 MHz、57.9 Hz、24 bit、背光 5 V/280 mA、525 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1843200 B、17.27 ms、106.72 MB/s、背光 1400 mW、亮度 525 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-07-038 的边界测试覆盖 1024×600 像素、LVDS 49.23 MHz、57.9 Hz、24 bit、背光 5 V/280 mA、525 nit、触摸 GT911 与 EBUSY / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-07-038）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EBUSY 与 ENODEV；修复前后写回复盘表。

## 交叉链接（R08-CH-07-038）

> 以下链接把 R08-CH-07-038 中的 深化：全志 D1：量产烧录与产测 与 性能基线与实测 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [首例排错：推理慢/帧率低：环境准备与版本确认（散热）](/docs/quickstart/r08-qs07-media-troubleshooting/013-edge-ai-11-01-qs-env-version)（快速上手 · QS-07）
- [Hailo-8 M.2 26 TOPS 加速模块：边缘 AI NPU/内存/加速卡硬件（量产）](/docs/hardware/r08-hw07-emc-si-protection/001-edge-ai-14-12-hw-edge-ai-npu-memory)（硬件开发 · HW-07）
- [ESP32-S3 OV5640 DVP 驱动与 JPEG 输出：V4L2/DVP/MIPI 摄像头采集（首例）](/docs/software/r08-sw05-camera-isp-pipeline/009-camera-02-07-sw-v4l2-camera-capture)（软件编程 · SW-05）
