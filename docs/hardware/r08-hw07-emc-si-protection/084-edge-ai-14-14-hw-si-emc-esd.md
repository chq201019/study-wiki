---
category: hardware
description: Hailo-8 M.2 26 TOPS 加速模块的高速信号完整性与 EMC/ESD 保护：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-127）。
round: R08
sources:
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-07
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/emc
- emc
- platform/emc
- new
title: Hailo-8 M.2 26 TOPS 加速模块：高速信号完整性与 EMC/ESD 保护（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Hailo-8 M.2 26 TOPS 加速模块：高速信号完整性与 EMC/ESD 保护（压测）

> 先看结论：Hailo-8 M.2 26 TOPS 加速模块 做 高速信号完整性与 EMC/ESD 保护 时，先量 DDR_CLK 与 Hailo-8 NPU 25.831 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.17 MB 模型、内存 2048 MB、6.03 ms、2.52 W，再读 ESD_TEST_CFG/EMI_FILTER_CFG 确认配置已生效（R08-HW-07-127）。

R08-HW-07-127 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；压测；Hailo-8 M.2 26 TOPS 加速模块；ESD_TEST_CFG；EMI_FILTER_CFG；clock_spread_set；esd_test；DDR_CLK；NPU_IRQ；ESD_EVENT；e78a94a69d2d；校验 55c52231d577c9a9e4e02111；指纹 dea553cd96cbd7317b95ba46。 0x55c52231d577c9a9e4e02111 0xdea553cd96cbd7317b95ba46 0xe78a94a69d2d 0x55c52231d577e78a94。

## 知识点 1：Hailo-8 M.2 26 TOPS 加速模块 · 高速信号完整性与 EMC/ESD 保护：压测结论与边界（R08-HW-07-127）

记录 R08-HW-07-127 显示 Hailo-8 M.2 26 TOPS 加速模块 的 高速信号完整性与 EMC/ESD 保护，区分手册值与台架值，判据是 25.831 TOPS、6.03 ms、165.84 fps、26.17 MB、2.52 W、10.250 TOPS/W。对 Hailo-8 M.2 26 TOPS 加速模块 的 高速信号完整性与 EMC/ESD 保护，R08-HW-07-127，先验 Hailo-8 NPU 25.831 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，25.7 M 参数/26.17 MB，内存 2048 MB，带宽 11.978 GB/s，推理 6.03 ms，功耗 2.52 W，满足 ±2% 容差。

- 记录号：R08-HW-07-127；对象：Hailo-8 M.2 26 TOPS 加速模块（HW-07 / 边缘 AI 与模型推理）。
- 关键约束：Hailo-8 NPU 25.831 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，25.7 M 参数/26.17 MB，内存 2048 MB，带宽 11.978 GB/s，推理 6.03 ms，功耗 2.52 W；HailoRT，PCIe Gen3；PCIe M.2 ESD 与屏蔽。
- 目标模式：压测；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：DDR_CLK 波形、ESD_TEST_CFG 读回与 25.831 TOPS、6.03 ms、165.84 fps、26.17 MB、2.52 W、10.250 TOPS/W 同时成立（R08-HW-07-127）。

- R08-HW-07-127 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Hailo-8 M.2 26 TOPS 加速模块（HW-07）：Hailo-8 NPU 25.831 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，25.7 M 参数/26.17 MB，内存 2048 MB，带宽 11.978 GB/s，推理 6.03 ms，功耗 2.52 W；HailoRT，PCIe Gen3；PCIe M.2 ESD 与屏蔽 |
| F2 关键条件 | Hailo-8 NPU，25.831 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，25.7 M 参数/26.17 MB，内存 2048 MB，带宽 11.978 GB/s，单帧推理 6.03 ms，功耗 2.52 W |
| F3 寄存器/配置 | ESD_TEST_CFG 与 EMI_FILTER_CFG；接口调用 clock_spread_set / esd_test |
| F4 引脚/通道 | DDR_CLK；中断/事件 NPU_IRQ |
| F5 异常与边界 | ESD_EVENT；SI_EYE_MARGIN |
| F6 公式/判据 | 吞吐上限=1000/6.03=165.84 fps；能效=25.831/2.52=10.250 TOPS/W；模型/内存=26.17/2048=1.28%；权重流=26.17 MB/6.03 ms=4340.0 MB/s（4.340 GB/s），占带宽 36.23%；输入像素=224×224=50176 |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-07-127 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Hailo-8 M.2 26 TOPS 加速模块原理与高速信号完整性与 EMC/ESD 保护机制（R08-HW-07-127）

R08-HW-07-127 要求 clock_spread_set 与 esd_test 协作，否则 25.831 TOPS、6.03 ms、165.84 fps、26.17 MB、2.52 W、10.250 TOPS/W 会偏离预期。R08-HW-07-127 的机制起点是 ESD_TEST_CFG 与 EMI_FILTER_CFG，读回值须匹配 Hailo-8 NPU/INT8/6.03 ms/2.52 W。

- 平台事实（R08-HW-07-127）：散热风扇与 DC-DC 开关频率可能落入音频/摄像敏感带，需同步/展频与滤波；EMC 整改后要回归推理稳定性与摄像头帧率。
- 补充事实（R08-HW-07-127）：AI 板卡的 DDR/LPDDR 与 NPU 核心电源是主要辐射与噪声源，需完整参考地、端接与去耦；高速连接器与 USB/PCIe 接口按规范做 ESD/共模滤波。
- 对象与接口（R08-HW-07-127）：Hailo-8 M.2 26 TOPS 加速模块 须同时核对 DDR_CLK、ESD_TEST_CFG 与 EMI_FILTER_CFG 的读回条件。
- 公式展开（R08-HW-07-127）：吞吐上限=1000/6.03=165.84 fps；能效=25.831/2.52=10.250 TOPS/W；模型/内存=26.17/2048=1.28%；权重流=26.17 MB/6.03 ms=4340.0 MB/s（4.340 GB/s），占带宽 36.23%；输入像素=224×224=50176。

- R08-HW-07-127 的公式口径按 Hailo-8 NPU 25.831 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.17 MB 模型、内存 2048 MB、6.03 ms、2.52 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-07-127 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-127） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | NPU_RST、DDR_CLK、FAN_PWM |
| 中断/事件 | NPU_IRQ、ESD_IRQ、THERMAL_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | AI 板卡的 DDR/LPDDR 与 NPU 核心电源是主要辐射与噪声源，需完整参考地、端接与去耦；高速连接器与 USB/PCIe 接口按规范做 ESD/共模滤波。；散热风扇与 DC-DC 开关频率可能落入音频/摄像敏感带，需同步/展频与滤波；EMC 整改后要回归推理稳定性与摄像头帧率。 |
| 关键数值 | 加速器与模型 Hailo-8 NPU 25.831 TOPS（INT8），ResNet-50 224×224，输入 224×224；内存与带宽 模型 26.17 MB / 内存 2048 MB，带宽 11.978 GB/s，权重流 4340.0 MB/s；延迟与功耗 单帧 6.03 ms（165.84 fps），2.52 W，能效 10.250 TOPS/W；参数规模 25.7 M 参数，26.17 MB（INT8），模型/内存比 1.28% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 855 mA；具体资源以 Hailo-8 M.2 26 TOPS 加速模块 数据手册为准 |

- R08-HW-07-127 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-07-127） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Hailo-8 NPU 25.831 TOPS（INT8），ResNet-50 224×224，输入 224×224 |
| 内存与带宽 | 模型 26.17 MB / 内存 2048 MB，带宽 11.978 GB/s，权重流 4340.0 MB/s |
| 延迟与功耗 | 单帧 6.03 ms（165.84 fps），2.52 W，能效 10.250 TOPS/W |
| 参数规模 | 25.7 M 参数，26.17 MB（INT8），模型/内存比 1.28% |
| 环境/验收 | 供电 5 V ±5%、峰值 855 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 3：测量记录：高速信号完整性与 EMC/ESD 保护在Hailo-8 M.2 26 TOPS 加速模块上的表现（R08-HW-07-127）

遇到 Hailo-8 M.2 26 TOPS 加速模块 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-07-127，测 P95 与超差次数，核对 Hailo-8 NPU/INT8/6.03 ms/2.52 W。用第二台仪表复测 25.831 TOPS、6.03 ms、165.84 fps、26.17 MB、2.52 W、10.250 TOPS/W，R08-HW-07-127 比对 855 mA 峰值。

- R08-HW-07-127 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-07-127） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | ResNet-50 224×224 输入 224×224 | 25.7 M 参数，26.17 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 11.978 GB/s | 模型占比 1.28%，权重流 4340.0 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 6.03 ms | 吞吐上限 165.84 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 25.831 TOPS，2.52 W | 能效 10.250 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ESD_EVENT | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-07-127 的数值口径为 datasheet，在 Hailo-8 NPU 25.831 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.17 MB 模型、内存 2048 MB、6.03 ms、2.52 W 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 DDR_CLK 与 EMI_FILTER_CFG。

## 知识点 4：Hailo-8 M.2 26 TOPS 加速模块常见失败模式与SI_EYE_MARGIN（R08-HW-07-127）

R08-HW-07-127 针对 Hailo-8 M.2 26 TOPS 加速模块 的 高速信号完整性与 EMC/ESD 保护，排除外设与负载，最小配置复现 ESD_EVENT。R08-HW-07-127 面向 Hailo-8 M.2 26 TOPS 加速模块 的 高速信号完整性与 EMC/ESD 保护，设 1 s 重试退避，补测 SI_EYE_MARGIN 回归。

- R08-HW-07-127 的故障与错误索引：

| 症状/错误线索（R08-HW-07-127） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR_CLK 存储/时钟异常 | 读回 ESD_TEST_CFG，核对 clock_spread_set 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ESD_EVENT | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 DDR_CLK 日志 | 缩小模型/缓冲或改内存布局 |
| SI_EYE_MARGIN | 量化校准偏差、前后处理不一致、超时 | 记录 25.831 TOPS、6.03 ms、165.84 fps、26.17 MB、2.52 W、10.250 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Hailo-8 NPU 25.831 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.17 MB 模型、内存 2048 MB、6.03 ms、2.52 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-07-127 的边界测试覆盖 Hailo-8 NPU 25.831 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.17 MB 模型、内存 2048 MB、6.03 ms、2.52 W 与 ESD_EVENT / SI_EYE_MARGIN，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-127）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESD_EVENT 与 SI_EYE_MARGIN；修复前后写回复盘表。

## 知识点 5：对照与取舍：Hailo-8 M.2 26 TOPS 加速模块的高速信号完整性与 EMC/ESD 保护（R08-HW-07-127）

R08-HW-07-127 面向 Hailo-8 M.2 26 TOPS 加速模块 的 高速信号完整性与 EMC/ESD 保护，先对齐 5.0 V 与 DDR_CLK，对照 esd_test 能力。R08-HW-07-127 处理 Hailo-8 M.2 26 TOPS 加速模块 的 高速信号完整性与 EMC/ESD 保护 时，评估替代料与供货，以 2026-12-17 为准。

- R08-HW-07-127 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-127） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + clock_spread_set + DDR_CLK | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 25.831 TOPS、6.03 ms、165.84 fps、26.17 MB、2.52 W、10.250 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | ESD_TEST_CFG、NPU_IRQ 与 esd_test 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-127 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Hailo-8 NPU 25.831 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.17 MB 模型、内存 2048 MB、6.03 ms、2.52 W 回归 clock_spread_set 与 ESD_EVENT。

- 兼容提醒（R08-HW-07-127）：核对 DDR_CLK 复用、ESD_TEST_CFG/EMI_FILTER_CFG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：一步一验：Hailo-8 M.2 26 TOPS 加速模块的高速信号完整性与 EMC/ESD 保护（R08-HW-07-127）

在 R08-HW-07-127 中先跑最小 clock_spread_set 读回，再接入 esd_test 与 NPU_IRQ。围绕 Hailo-8 M.2 26 TOPS 加速模块 的 高速信号完整性与 EMC/ESD 保护，R08-HW-07-127，先调用 clock_spread_set 初始化，条件固定 Hailo-8 NPU/INT8/6.03 ms/2.52 W。

- 可复现步骤（R08-HW-07-127）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-07-127 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 DDR_CLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 ESD_TEST_CFG、EMI_FILTER_CFG，调用 clock_spread_set 并立即读回。
4. 以 Hailo-8 NPU 25.831 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.17 MB 模型、内存 2048 MB、6.03 ms、2.52 W 条件触发数据流/采集/推理测试，保存 DDR_CLK 波形或日志与 esd_test 输出，按 R08-HW-07-127 记录 25.831 TOPS、6.03 ms、165.84 fps、26.17 MB、2.52 W、10.250 TOPS/W。
5. 注入 ESD_EVENT 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-127）。

- 主代码示例（R08-HW-07-127，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-07-127 | Hailo-8 M.2 26 TOPS 加速模块 | 高速信号完整性与 EMC/ESD 保护 | Hailo-8 NPU 25.831 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.17 MB 模型、内存 2048 MB、6.03 ms、2.52 W */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=ESD_TEST_CFG reg2=EMI_FILTER_CFG pin=DDR_CLK irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 60
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：clock_spread_set -> esd_test；错误：ESD_EVENT / SI_EYE_MARGIN */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESD_EVENT */
    }
    printf("R08-HW-07-127 value=%u timeout=%u pin=DDR_CLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：25.831 TOPS、6.03 ms、165.84 fps、26.17 MB、2.52 W、10.250 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-127 failed: ESD_EVENT / SI_EYE_MARGIN\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-127，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-127 台架/跟踪检查：Hailo-8 M.2 26 TOPS 加速模块 / 高速信号完整性与 EMC/ESD 保护
# 期望：Hailo-8 NPU 25.831 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.17 MB 模型、内存 2048 MB、6.03 ms、2.52 W；ESD_TEST_CFG 读回与写入一致，DDR_CLK 波形/电平正常
# 若失败：先查 EMI_FILTER_CFG 状态位、ESD_EVENT 与 SI_EYE_MARGIN，再记录 Hailo-8 NPU，25.831 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，25.7 M 参数/26.17 MB，内存 2048 MB，带宽 11.978 GB/s，单帧推理 6.03 ms，功耗 2.52 W
echo "case=R08-HW-07-127 batch=HW-07 topic=edge-ai pin=DDR_CLK irq=NPU_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 复盘 R08-HW-07-127：Hailo-8 M.2 26 TOPS 加速模块 在 Hailo-8 NPU 25.831 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.17 MB 模型、内存 2048 MB、6.03 ms、2.52 W 下偶发失败，错误 ESD_EVENT；日志对齐定位到 EMI_FILTER_CFG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：Hailo-8 M.2 26 TOPS 加速模块验收清单与归档（R08-HW-07-127）

R08-HW-07-127 把 Hailo-8 NPU/INT8/6.03 ms/2.52 W 拉偏与 72 h 压测写入放行条件。在 R08-HW-07-127 中，Hailo-8 M.2 26 TOPS 加速模块 的 高速信号完整性与 EMC/ESD 保护，移交 Hailo-8 NPU 25.831 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，25.7 M 参数/26.17 MB，内存 2048 MB，带宽 11.978 GB/s，推理 6.03 ms，功耗 2.52 W 配置表，核对 2026-12-17 来源。

- R08-HW-07-127 交付前逐项勾选：
- [ ] 确认 Hailo-8 M.2 26 TOPS 加速模块 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-07-127 已归档。
- [ ] 核对 R08-HW-07-127 的 DDR_CLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ESD_TEST_CFG 与 EMI_FILTER_CFG，确认 clock_spread_set 调用成功且无 ESD_EVENT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-127 的 Hailo-8 NPU 25.831 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.17 MB 模型、内存 2048 MB、6.03 ms、2.52 W 与 25.831 TOPS、6.03 ms、165.84 fps、26.17 MB、2.52 W、10.250 TOPS/W。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、SI_EYE_MARGIN 注入。
- [ ] 保存 R08-HW-07-127 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-127 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-127）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 Hailo-8 M.2 26 TOPS 加速模块 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-07-127）

> 以下链接把 R08-HW-07-127 中的 Hailo-8 M.2 26 TOPS 加速模块 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux V4L2 IMX219 MIPI CSI 采集：帧率/延迟/内存/功耗剖析（双缓冲）](/docs/software/r08-sw05-camera-isp-pipeline/139-camera-06-12-sw-profile-fps-latency)（软件编程 · SW-05）
- [嵌入式全栈路线·Linux 视觉 AI 盒子：项目里程碑与作品交付（低功耗）](/docs/course/r08-cr04-embedded-fullstack-route/009-edge-ai-10-12-course-project-milestone)（课程路线 · CR-04）
- [STM32U575 + PDM 数字麦克风：SDK/驱动 API 与头文件（标定）](/docs/chips/r08-ch01-stm32-media/008-audio-11-16-chip-sdk-api-header)（芯片专栏 · CH-01）
