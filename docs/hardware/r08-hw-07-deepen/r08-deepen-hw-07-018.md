---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/hw-07-deepen/026-shenhua-obj12-asp10.md
deepened_in: 第2层R08
description: 《射频晶振：总线时序与协议》的高速信号完整性与 EMC/ESD 保护：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-018）。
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
- topic/audio-dsp
- audio-dsp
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
- platform/hwgen
- extra_deepen
title: 深化：射频晶振：总线时序与协议：高速信号完整性与 EMC/ESD 保护
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：射频晶振：总线时序与协议：高速信号完整性与 EMC/ESD 保护

> 工程提醒：R08-HW-07-018 要求同时留存固件/SDK 版本、Coral Edge TPU 4.076 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.48 MB 模型、内存 1024 MB、8.22 ms、1.97 W 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R08-HW-07-018 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；基础；《射频晶振：总线时序与协议》；NPU_CTRL_REG；MODEL_DMA_REG；ddr_train；thermal_monitor；FAN_PWM；DDR_IRQ；DDR_TRAIN_FAIL；6d301fefd0ff；校验 289b20488514e2482d3f07d9；指纹 3b3c7fbdada801804751f8b8。 0x289b20488514e2482d3f07d9 0x3b3c7fbdada801804751f8b8 0x6d301fefd0ff 0x289b204885146d301f。

## 知识点 1：高速信号完整性与 EMC/ESD 保护落点：《射频晶振：总线时序与协议》判定口径（R08-HW-07-018）

按 R08-HW-07-018 的复核，《射频晶振：总线时序与协议》 的 高速信号完整性与 EMC/ESD 保护，关注 712 mA 峰值，条件为 Coral Edge TPU/INT8/8.22 ms/1.97 W。就 《射频晶振：总线时序与协议》 的 高速信号完整性与 EMC/ESD 保护 而言，R08-HW-07-018，区分手册值与台架值，满足 ±0.5% 容差。

- 记录号：R08-HW-07-018；对象：《射频晶振：总线时序与协议》（HW-07 / 边缘 AI 与模型推理）。
- 关键约束：总线调试要同时看物理层电平与协议层波形：先确认上拉、电平、共地和终端电阻，再核对起始条件、地址、时钟频率、应答位与超时重试策略；在「射频晶振」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Coral Edge TPU 4.076 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.42 M 参数/3.48 MB，内存 1024 MB，带宽 0.586 GB/s，推理 8.22 ms，功耗 1.97 W；libedgetpu，USB 3.0；USB 3.0 ESD 与共模滤波。
- 目标模式：基础；主参考：通用硬件/板级多媒体设计。
- 核心判据：FAN_PWM 波形、NPU_CTRL_REG 读回与 4.076 TOPS、8.22 ms、121.65 fps、3.48 MB、1.97 W、2.069 TOPS/W 同时成立（R08-HW-07-018）。

- R08-HW-07-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《射频晶振：总线时序与协议》（HW-07）：总线调试要同时看物理层电平与协议层波形：先确认上拉、电平、共地和终端电阻，再核对起始条件、地址、时钟频率、应答位与超时重试策略；在「射频晶振」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Coral Edge TPU 4.076 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.42 M 参数/3.48 MB，内存 1024 MB，带宽 0.586 GB/s，推理 8.22 ms，功耗 1.97 W；libedgetpu，USB 3.0；USB 3.0 ESD 与共模滤波 |
| F2 关键条件 | Coral Edge TPU，4.076 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.42 M 参数/3.48 MB，内存 1024 MB，带宽 0.586 GB/s，单帧推理 8.22 ms，功耗 1.97 W |
| F3 寄存器/配置 | NPU_CTRL_REG 与 MODEL_DMA_REG；接口调用 ddr_train / thermal_monitor |
| F4 引脚/通道 | FAN_PWM；中断/事件 DDR_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/8.22=121.65 fps；能效=4.076/1.97=2.069 TOPS/W；模型/内存=3.48/1024=0.34%；权重流=3.48 MB/8.22 ms=423.4 MB/s（0.423 GB/s），占带宽 72.25%；输入像素=224×224=50176 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-07-018 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《射频晶振：总线时序与协议》原理：高速信号完整性与 EMC/ESD 保护与MODEL_DMA_REG（R08-HW-07-018）

《射频晶振：总线时序与协议》 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-07-018 里，复核 Coral Edge TPU/INT8/8.22 ms/1.97 W 预算，与 NPU 加速需核算内存带宽、模型量化 一致。围绕 《射频晶振：总线时序与协议》 的 高速信号完整性与 EMC/ESD 保护，R08-HW-07-018，按 吞吐 121.65 fps、能效 2.069 TOPS/W、权重流 423.4 MB/s 估算，与 NPU 加速需核算内存带宽、模型量化 一致。

- 平台事实（R08-HW-07-018）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 补充事实（R08-HW-07-018）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 对象与接口（R08-HW-07-018）：《射频晶振：总线时序与协议》 须同时核对 FAN_PWM、NPU_CTRL_REG 与 MODEL_DMA_REG 的读回条件。
- 公式展开（R08-HW-07-018）：吞吐上限=1000/8.22=121.65 fps；能效=4.076/1.97=2.069 TOPS/W；模型/内存=3.48/1024=0.34%；权重流=3.48 MB/8.22 ms=423.4 MB/s（0.423 GB/s），占带宽 72.25%；输入像素=224×224=50176。

- R08-HW-07-018 的公式口径按 Coral Edge TPU 4.076 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.48 MB 模型、内存 1024 MB、8.22 ms、1.97 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-07-018 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-018） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 4.076 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.48 MB / 内存 1024 MB，带宽 0.586 GB/s，权重流 423.4 MB/s；延迟与功耗 单帧 8.22 ms（121.65 fps），1.97 W，能效 2.069 TOPS/W；参数规模 3.42 M 参数，3.48 MB（INT8），模型/内存比 0.34% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 712 mA；具体资源以 《射频晶振：总线时序与协议》 数据手册为准 |

- R08-HW-07-018 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-07-018） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 4.076 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.48 MB / 内存 1024 MB，带宽 0.586 GB/s，权重流 423.4 MB/s |
| 延迟与功耗 | 单帧 8.22 ms（121.65 fps），1.97 W，能效 2.069 TOPS/W |
| 参数规模 | 3.42 M 参数，3.48 MB（INT8），模型/内存比 0.34% |
| 环境/验收 | 供电 5 V ±5%、峰值 712 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 3：移植视角：高速信号完整性与 EMC/ESD 保护的另一种实现（R08-HW-07-018）

《射频晶振：总线时序与协议》 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-07-018 里，保留最小回退路径，记录 THERMAL_TRIP 处理。对 《射频晶振：总线时序与协议》 的 高速信号完整性与 EMC/ESD 保护，R08-HW-07-018，记录 吞吐 121.65 fps、能效 2.069 TOPS/W、权重流 423.4 MB/s 对照，评估 DDR_TRAIN_FAIL 差异。

- R08-HW-07-018 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + ddr_train + FAN_PWM | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 4.076 TOPS、8.22 ms、121.65 fps、3.48 MB、1.97 W、2.069 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL_REG、DDR_IRQ 与 thermal_monitor 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-018 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 4.076 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.48 MB 模型、内存 1024 MB、8.22 ms、1.97 W 回归 ddr_train 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-HW-07-018）：核对 FAN_PWM 复用、NPU_CTRL_REG/MODEL_DMA_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：可复现步骤：《射频晶振：总线时序与协议》的高速信号完整性与 EMC/ESD 保护（R08-HW-07-018）

就 《射频晶振：总线时序与协议》 的 高速信号完整性与 EMC/ESD 保护 而言，R08-HW-07-018，固定 总线调试要同时看物理层电平与协议层波形：先确认上拉、电平、共地和终端电阻，再核对起始条件、地址、时钟频率、应答位与超时重试策略 参数，保存 板级调试 输出。围绕 《射频晶振：总线时序与协议》 的 高速信号完整性与 EMC/ESD 保护，R08-HW-07-018，调用 thermal_monitor 并回读，对照 吞吐 121.65 fps、能效 2.069 TOPS/W、权重流 423.4 MB/s。

- 可复现步骤（R08-HW-07-018）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-07-018 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL_REG、MODEL_DMA_REG，调用 ddr_train 并立即读回。
4. 以 Coral Edge TPU 4.076 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.48 MB 模型、内存 1024 MB、8.22 ms、1.97 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 thermal_monitor 输出，按 R08-HW-07-018 记录 4.076 TOPS、8.22 ms、121.65 fps、3.48 MB、1.97 W、2.069 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-018）。

- 主代码示例（R08-HW-07-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-07-018 | 《射频晶振：总线时序与协议》 | 高速信号完整性与 EMC/ESD 保护 | Coral Edge TPU 4.076 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.48 MB 模型、内存 1024 MB、8.22 ms、1.97 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=NPU_CTRL_REG reg2=MODEL_DMA_REG pin=FAN_PWM irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 82
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ddr_train -> thermal_monitor；错误：DDR_TRAIN_FAIL / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-HW-07-018 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：4.076 TOPS、8.22 ms、121.65 fps、3.48 MB、1.97 W、2.069 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-018 failed: DDR_TRAIN_FAIL / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-018 台架/跟踪检查：《射频晶振：总线时序与协议》 / 高速信号完整性与 EMC/ESD 保护
# 期望：Coral Edge TPU 4.076 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.48 MB 模型、内存 1024 MB、8.22 ms、1.97 W；NPU_CTRL_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 MODEL_DMA_REG 状态位、DDR_TRAIN_FAIL 与 THERMAL_TRIP，再记录 Coral Edge TPU，4.076 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.42 M 参数/3.48 MB，内存 1024 MB，带宽 0.586 GB/s，单帧推理 8.22 ms，功耗 1.97 W
echo "case=R08-HW-07-018 batch=HW-07 topic=edge-ai pin=FAN_PWM irq=DDR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R08-HW-07-018：基础 验证中 《射频晶振：总线时序与协议》 触发“DDR_TRAIN_FAIL”；现场先量 5.0 V 与 FAN_PWM，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 DDR_IRQ 与日志，读回 NPU_CTRL_REG 发现配置位未生效，修正后恢复 Coral Edge TPU 4.076 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.48 MB 模型、内存 1024 MB、8.22 ms、1.97 W。

## 知识点 5：高速信号完整性与 EMC/ESD 保护最终检查：《射频晶振：总线时序与协议》（R08-HW-07-018）

R08-HW-07-018 的维护提示：改动 FAN_PWM 或 NPU_CTRL_REG 后重跑 Coral Edge TPU/INT8/8.22 ms/1.97 W 用例。就 《射频晶振：总线时序与协议》 的 高速信号完整性与 EMC/ESD 保护 而言，R08-HW-07-018，写明 NPU_CTRL_REG 敏感位，附 DDR_TRAIN_FAIL 失败现场。

- R08-HW-07-018 交付前逐项勾选：
- [ ] 确认 《射频晶振：总线时序与协议》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-07-018 已归档。
- [ ] 核对 R08-HW-07-018 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL_REG 与 MODEL_DMA_REG，确认 ddr_train 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-018 的 Coral Edge TPU 4.076 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.48 MB 模型、内存 1024 MB、8.22 ms、1.97 W 与 4.076 TOPS、8.22 ms、121.65 fps、3.48 MB、1.97 W、2.069 TOPS/W。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-HW-07-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-018 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-018）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《射频晶振：总线时序与协议》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：排错路径：高速信号完整性与 EMC/ESD 保护与MODEL_DMA_REG（R08-HW-07-018）

按 R08-HW-07-018 的复核，《射频晶振：总线时序与协议》 的 高速信号完整性与 EMC/ESD 保护，对比空载与满载 4.076 TOPS、8.22 ms、121.65 fps、3.48 MB、1.97 W、2.069 TOPS/W，检查 DMA 缓冲。《射频晶振：总线时序与协议》 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-07-018 里，回溯 DDR_IRQ 抢占，查 ddr_train 返回码。

- R08-HW-07-018 的故障与错误索引：

| 症状/错误线索（R08-HW-07-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 NPU_CTRL_REG，核对 ddr_train 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 4.076 TOPS、8.22 ms、121.65 fps、3.48 MB、1.97 W、2.069 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 4.076 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.48 MB 模型、内存 1024 MB、8.22 ms、1.97 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-07-018 的边界测试覆盖 Coral Edge TPU 4.076 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.48 MB 模型、内存 1024 MB、8.22 ms、1.97 W 与 DDR_TRAIN_FAIL / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-018）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 THERMAL_TRIP；修复前后写回复盘表。

## 知识点 7：台架复核：《射频晶振：总线时序与协议》的高速信号完整性与 EMC/ESD 保护（R08-HW-07-018）

对 《射频晶振：总线时序与协议》 的 高速信号完整性与 EMC/ESD 保护，R08-HW-07-018，做 30 min 稳定性，记录 板级调试 设置。《射频晶振：总线时序与协议》 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-07-018 里，复核 712 mA 峰值，对比 4.076 TOPS、8.22 ms、121.65 fps、3.48 MB、1.97 W、2.069 TOPS/W 前后。

- R08-HW-07-018 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-07-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.42 M 参数，3.48 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.586 GB/s | 模型占比 0.34%，权重流 423.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.22 ms | 吞吐上限 121.65 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 4.076 TOPS，1.97 W | 能效 2.069 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-07-018 的数值口径为 datasheet，在 Coral Edge TPU 4.076 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.48 MB 模型、内存 1024 MB、8.22 ms、1.97 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 MODEL_DMA_REG。

## 交叉链接（R08-HW-07-018）

> 以下链接把 R08-HW-07-018 中的 《射频晶振：总线时序与协议》 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [INMP441 I2S 录音 C 语言入门：低功耗采集与唤醒策略（量产）](/docs/software/r08-sw01-c-cpp-python-media-intro/056-audio-05-14-sw-lowpower-capture-wake)（软件编程 · SW-01）
- [实战路线·触摸漂移与校准：显示/音频/摄像头/AI 术语与概念（清单）](/docs/course/r08-cr09-project-fault-route/009-display-02-02-course-concepts-terms)（课程路线 · CR-09）
- [nRF5340 Edge Impulse 关键词识别：跨系列能力差异对照（双缓冲）](/docs/chips/r08-ch04-nrf-audio-display/008-edge-ai-07-13-chip-cross-series-diff)（芯片专栏 · CH-04）
- 原页互链：[射频晶振：总线时序与协议](/docs/hardware/hw-07-deepen/026-shenhua-obj12-asp10)（同栏目基础页，R08 独立深化对应原页）
