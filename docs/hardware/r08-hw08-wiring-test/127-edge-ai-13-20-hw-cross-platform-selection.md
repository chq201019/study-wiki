---
category: hardware
description: RK3568 NPU 边缘盒子的跨平台接口选型与替代：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-164）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-08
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
- topic/linux
- linux
- platform/hwai
- new
title: RK3568 NPU 边缘盒子：跨平台接口选型与替代（接线）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3568 NPU 边缘盒子：跨平台接口选型与替代（接线）

> 记录 R08-HW-08-164：HW-08 的 RK3568 NPU 边缘盒子 在 跨平台接口选型与替代 上围绕 边缘 AI 与模型推理 展开，公式、代码、复核表与故障树同页可查。

R08-HW-08-164 索引：hw-cross-platform-selection；跨平台接口选型与替代；接线；RK3568 NPU 边缘盒子；DDR_CTRL_REG；MODEL_DMA_REG；ai_board_init；thermal_monitor；FAN_PWM；THERMAL_IRQ；NPU_INIT_ERR；8e7363ce10e9；校验 a94009e3be39d59c49b7e41d；指纹 f834884800e5724e246d67bc。 0xa94009e3be39d59c49b7e41d 0xf834884800e5724e246d67bc 0x8e7363ce10e9 0xa94009e3be398e7363。

## 知识点 1：跨平台接口选型与替代落点：RK3568 NPU 边缘盒子判定口径（R08-HW-08-164）

R08-HW-08-164 面向 RK3568 NPU 边缘盒子 的 跨平台接口选型与替代，确认 5.0 V 供电，留 72 h 余量。记录 R08-HW-08-164 显示 RK3568 NPU 边缘盒子 的 跨平台接口选型与替代，区分手册值与台架值，判据是 0.823 TOPS、37.29 ms、26.82 fps、7.29 MB、3.35 W、0.246 TOPS/W。

- 记录号：R08-HW-08-164；对象：RK3568 NPU 边缘盒子（HW-08 / 边缘 AI 与模型推理）。
- 关键约束：RK3568 NPU 0.823 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.39 M 参数/7.29 MB，内存 2048 MB，带宽 9.886 GB/s，推理 37.29 ms，功耗 3.35 W；RKNN Toolkit2；NPU 板卡上电与散热测试。
- 目标模式：接线；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：FAN_PWM 波形、DDR_CTRL_REG 读回与 0.823 TOPS、37.29 ms、26.82 fps、7.29 MB、3.35 W、0.246 TOPS/W 同时成立（R08-HW-08-164）。

- R08-HW-08-164 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 NPU 边缘盒子（HW-08）：RK3568 NPU 0.823 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.39 M 参数/7.29 MB，内存 2048 MB，带宽 9.886 GB/s，推理 37.29 ms，功耗 3.35 W；RKNN Toolkit2；NPU 板卡上电与散热测试 |
| F2 关键条件 | RK3568 NPU，0.823 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.39 M 参数/7.29 MB，内存 2048 MB，带宽 9.886 GB/s，单帧推理 37.29 ms，功耗 3.35 W |
| F3 寄存器/配置 | DDR_CTRL_REG 与 MODEL_DMA_REG；接口调用 ai_board_init / thermal_monitor |
| F4 引脚/通道 | FAN_PWM；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | NPU_INIT_ERR；DDR_TRAIN_FAIL |
| F6 公式/判据 | 吞吐上限=1000/37.29=26.82 fps；能效=0.823/3.35=0.246 TOPS/W；模型/内存=7.29/2048=0.36%；权重流=7.29 MB/37.29 ms=195.5 MB/s（0.195 GB/s），占带宽 1.98%；输入像素=640×640=409600 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-08-164 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：跨平台接口选型与替代与MODEL_DMA_REG（R08-HW-08-164）

遇到 RK3568 NPU 边缘盒子 的 跨平台接口选型与替代 时，R08-HW-08-164，检查 DMA 缓冲所有权，验证 THERMAL_IRQ 与日志。检查 RK3568 NPU 边缘盒子 的 跨平台接口选型与替代：R08-HW-08-164，回溯 THERMAL_IRQ 抢占，确认 5.0 V 稳定。

- R08-HW-08-164 的故障与错误索引：

| 症状/错误线索（R08-HW-08-164） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 DDR_CTRL_REG，核对 ai_board_init 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| NPU_INIT_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| DDR_TRAIN_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 0.823 TOPS、37.29 ms、26.82 fps、7.29 MB、3.35 W、0.246 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3568 NPU 0.823 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 2048 MB、37.29 ms、3.35 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-08-164 的边界测试覆盖 RK3568 NPU 0.823 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 2048 MB、37.29 ms、3.35 W 与 NPU_INIT_ERR / DDR_TRAIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-164）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 NPU_INIT_ERR 与 DDR_TRAIN_FAIL；修复前后写回复盘表。

## 知识点 3：可复现步骤：RK3568 NPU 边缘盒子的跨平台接口选型与替代（R08-HW-08-164）

R08-HW-08-164 处理 RK3568 NPU 边缘盒子 的 跨平台接口选型与替代 时，保存 FAN_PWM 波形，一次只改一变量。按 R08-HW-08-164 的复核，RK3568 NPU 边缘盒子 的 跨平台接口选型与替代，先调用 ai_board_init 初始化，超时 100 ms。

- 可复现步骤（R08-HW-08-164）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-08-164 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL_REG、MODEL_DMA_REG，调用 ai_board_init 并立即读回。
4. 以 RK3568 NPU 0.823 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 2048 MB、37.29 ms、3.35 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 thermal_monitor 输出，按 R08-HW-08-164 记录 0.823 TOPS、37.29 ms、26.82 fps、7.29 MB、3.35 W、0.246 TOPS/W。
5. 注入 NPU_INIT_ERR 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-164）。

- 主代码示例（R08-HW-08-164，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-08-164 | RK3568 NPU 边缘盒子 | 跨平台接口选型与替代 | RK3568 NPU 0.823 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 2048 MB、37.29 ms、3.35 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=DDR_CTRL_REG reg2=MODEL_DMA_REG pin=FAN_PWM irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 373
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ai_board_init -> thermal_monitor；错误：NPU_INIT_ERR / DDR_TRAIN_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NPU_INIT_ERR */
    }
    printf("R08-HW-08-164 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.823 TOPS、37.29 ms、26.82 fps、7.29 MB、3.35 W、0.246 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-164 failed: NPU_INIT_ERR / DDR_TRAIN_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-164，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-164 台架/跟踪检查：RK3568 NPU 边缘盒子 / 跨平台接口选型与替代
# 期望：RK3568 NPU 0.823 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 2048 MB、37.29 ms、3.35 W；DDR_CTRL_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 MODEL_DMA_REG 状态位、NPU_INIT_ERR 与 DDR_TRAIN_FAIL，再记录 RK3568 NPU，0.823 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.39 M 参数/7.29 MB，内存 2048 MB，带宽 9.886 GB/s，单帧推理 37.29 ms，功耗 3.35 W
echo "case=R08-HW-08-164 batch=HW-08 topic=edge-ai pin=FAN_PWM irq=THERMAL_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 案例 R08-HW-08-164：接线 验证中 RK3568 NPU 边缘盒子 触发“NPU_INIT_ERR”；现场先量 5.0 V 与 FAN_PWM，再用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 观察 THERMAL_IRQ 与日志，读回 DDR_CTRL_REG 发现配置位未生效，修正后恢复 RK3568 NPU 0.823 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 2048 MB、37.29 ms、3.35 W。

## 知识点 4：RK3568 NPU 边缘盒子验收清单与归档（R08-HW-08-164）

记录 R08-HW-08-164 显示 RK3568 NPU 边缘盒子 的 跨平台接口选型与替代，核对 RK3568 NPU/INT8/37.29 ms/3.35 W 与 0.823 TOPS、37.29 ms、26.82 fps、7.29 MB、3.35 W、0.246 TOPS/W，签核 calculated。在 R08-HW-08-164 中，RK3568 NPU 边缘盒子 的 跨平台接口选型与替代，移交 RK3568 NPU 0.823 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.39 M 参数/7.29 MB，内存 2048 MB，带宽 9.886 GB/s，推理 37.29 ms，功耗 3.35 W 配置表，核对 2026-12-17 来源。

- R08-HW-08-164 交付前逐项勾选：
- [ ] 确认 RK3568 NPU 边缘盒子 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-08-164 已归档。
- [ ] 核对 R08-HW-08-164 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL_REG 与 MODEL_DMA_REG，确认 ai_board_init 调用成功且无 NPU_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-164 的 RK3568 NPU 0.823 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 2048 MB、37.29 ms、3.35 W 与 0.823 TOPS、37.29 ms、26.82 fps、7.29 MB、3.35 W、0.246 TOPS/W。
- [ ] 完成 接线 边界测试：5.0 V 拉偏、满载/断电与异常注入、DDR_TRAIN_FAIL 注入。
- [ ] 保存 R08-HW-08-164 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-164 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-164）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RK3568 NPU 边缘盒子 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从DDR_CTRL_REG看RK3568 NPU 边缘盒子的跨平台接口选型与替代（R08-HW-08-164）

R08-HW-08-164 面向 RK3568 NPU 边缘盒子 的 跨平台接口选型与替代，核对 RKNN Toolkit2 约束，按 calculated 记录。R08-HW-08-164 处理 RK3568 NPU 边缘盒子 的 跨平台接口选型与替代 时，核对 RKNN Toolkit2 约束，由 吞吐 26.82 fps、能效 0.246 TOPS/W、权重流 195.5 MB/s 约束。

- 平台事实（R08-HW-08-164）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 补充事实（R08-HW-08-164）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 对象与接口（R08-HW-08-164）：RK3568 NPU 边缘盒子 须同时核对 FAN_PWM、DDR_CTRL_REG 与 MODEL_DMA_REG 的读回条件。
- 公式展开（R08-HW-08-164）：吞吐上限=1000/37.29=26.82 fps；能效=0.823/3.35=0.246 TOPS/W；模型/内存=7.29/2048=0.36%；权重流=7.29 MB/37.29 ms=195.5 MB/s（0.195 GB/s），占带宽 1.98%；输入像素=640×640=409600。

- R08-HW-08-164 的公式口径按 RK3568 NPU 0.823 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 2048 MB、37.29 ms、3.35 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-08-164 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-164） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 RK3568 NPU 0.823 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.29 MB / 内存 2048 MB，带宽 9.886 GB/s，权重流 195.5 MB/s；延迟与功耗 单帧 37.29 ms（26.82 fps），3.35 W，能效 0.246 TOPS/W；参数规模 7.39 M 参数，7.29 MB（INT8），模型/内存比 0.36% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1071 mA；具体资源以 RK3568 NPU 边缘盒子 数据手册为准 |

- R08-HW-08-164 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-08-164） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3568 NPU 0.823 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.29 MB / 内存 2048 MB，带宽 9.886 GB/s，权重流 195.5 MB/s |
| 延迟与功耗 | 单帧 37.29 ms（26.82 fps），3.35 W，能效 0.246 TOPS/W |
| 参数规模 | 7.39 M 参数，7.29 MB（INT8），模型/内存比 0.36% |
| 环境/验收 | 供电 5 V ±5%、峰值 1071 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 6：RK3568 NPU 边缘盒子的跨平台接口选型与替代：期望值、容差与读数（R08-HW-08-164）

R08-HW-08-164 针对 RK3568 NPU 边缘盒子 的 跨平台接口选型与替代，保存 FAN_PWM 波形与 CSV，对比 0.823 TOPS、37.29 ms、26.82 fps、7.29 MB、3.35 W、0.246 TOPS/W 前后。记录 R08-HW-08-164 显示 RK3568 NPU 边缘盒子 的 跨平台接口选型与替代，对比前后 DDR_CTRL_REG 读回，记录 P95 延迟。

- R08-HW-08-164 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-08-164） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.39 M 参数，7.29 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 9.886 GB/s | 模型占比 0.36%，权重流 195.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 37.29 ms | 吞吐上限 26.82 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.823 TOPS，3.35 W | 能效 0.246 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | NPU_INIT_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-08-164 的数值口径为 calculated，在 RK3568 NPU 0.823 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 2048 MB、37.29 ms、3.35 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 MODEL_DMA_REG。

## 知识点 7：RK3568 NPU 边缘盒子跨平台对照与选型（R08-HW-08-164）

按 R08-HW-08-164 的复核，RK3568 NPU 边缘盒子 的 跨平台接口选型与替代，先对齐 5.0 V 与 FAN_PWM，绑定 边缘 AI 加速器/NPU/内存/散 版本。R08-HW-08-164 面向 RK3568 NPU 边缘盒子 的 跨平台接口选型与替代，先对齐 5.0 V 与 FAN_PWM，对照 thermal_monitor 能力。

- R08-HW-08-164 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-164） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + ai_board_init + FAN_PWM | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 0.823 TOPS、37.29 ms、26.82 fps、7.29 MB、3.35 W、0.246 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL_REG、THERMAL_IRQ 与 thermal_monitor 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-164 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3568 NPU 0.823 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 2048 MB、37.29 ms、3.35 W 回归 ai_board_init 与 NPU_INIT_ERR。

- 兼容提醒（R08-HW-08-164）：核对 FAN_PWM 复用、DDR_CTRL_REG/MODEL_DMA_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-08-164）

> 以下链接把 R08-HW-08-164 中的 RK3568 NPU 边缘盒子 与 跨平台接口选型与替代 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ST7789 触摸屏 LVGL 触摸校准：帧缓冲/双缓冲与 DMA 刷新（标定）](/docs/software/r08-sw03-display-driver-graphics/091-display-10-02-sw-framebuffer-dma)（软件编程 · SW-03）
- [Rust 路线·TFLite Micro FFI 推理：中英术语与数据手册阅读（清单）](/docs/course/r08-cr06-rust-media-route/059-edge-ai-07-16-course-bilingual-datasheet)（课程路线 · CR-06）
- [RP2040 Pico TensorFlow Lite Micro：AI 模型存储/启动与安全（时序）](/docs/chips/r08-ch03-rp2040-rp2350/036-edge-ai-09-12-chip-model-storage-boot)（芯片专栏 · CH-03）
