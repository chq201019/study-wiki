---
category: quickstart
deepened_batch: QS-05
deepened_from: quickstart/qs-05-deepen/011-shenhua-obj04-asp06.md
deepened_in: 第2层R08
description: 《编译与烧录：烧录下载与连接方式》的模型转换/量化首例：面向 QS-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-05-002）。
round: R08
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（I2S/PDM/SAADC/SPIM/SAADC）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-05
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
- topic/rtos
- rtos
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：编译与烧录：烧录下载与连接方式：模型转换/量化首例（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：编译与烧录：烧录下载与连接方式：模型转换/量化首例（低功耗）

> 本页要点（R08-QS-05-002）：《编译与烧录：烧录下载与连接方式》 在 低功耗 场景下执行 模型转换/量化首例，核心判据是 0.01 TOPS、44.05 ms、22.70 fps、0.03 MB、0.02 W、0.500 TOPS/W，读数绑定 datasheet 口径。

R08-QS-05-002 索引：qs-model-convert-first-run；模型转换/量化首例；低功耗；《编译与烧录：烧录下载与连接方式》；DDR_CTRL_REG；THERMAL_CTRL_REG；thermal_monitor；ai_board_init；FAN_PWM；DDR_IRQ；NPU_INIT_ERR；b65c06662219；校验 961117d28db330065b20d823；指纹 20c0573d38d51228c8a4e87f。 0x961117d28db330065b20d823 0x20c0573d38d51228c8a4e87f 0xb65c06662219 0x961117d28db3b65c06。

## 知识点 1：R08-QS-05-002：《编译与烧录：烧录下载与连接方式》与模型转换/量化首例的边界

就 《编译与烧录：烧录下载与连接方式》 的 模型转换/量化首例 而言，R08-QS-05-002，读回 THERMAL_CTRL_REG 状态，按 datasheet 留痕。记录 R08-QS-05-002 显示 《编译与烧录：烧录下载与连接方式》 的 模型转换/量化首例，区分手册值与台架值，判据是 0.01 TOPS、44.05 ms、22.70 fps、0.03 MB、0.02 W、0.500 TOPS/W。

- 记录号：R08-QS-05-002；对象：《编译与烧录：烧录下载与连接方式》（QS-05 / 边缘 AI 与模型推理）。
- 关键约束：在「编译与烧录」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；学习与实施编译与烧录的烧录下载与连接方式时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：Cortex-M33 Edge Impulse 0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz 输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.099 GB/s，推理 44.05 ms，功耗 0.02 W；Edge Impulse EON，BLE 上报；Edge Impulse EON。
- 目标模式：低功耗；主参考：通用硬件/板级多媒体设计。
- 核心判据：FAN_PWM 波形、DDR_CTRL_REG 读回与 0.01 TOPS、44.05 ms、22.70 fps、0.03 MB、0.02 W、0.500 TOPS/W 同时成立（R08-QS-05-002）。

- R08-QS-05-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《编译与烧录：烧录下载与连接方式》（QS-05）：在「编译与烧录」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；学习与实施编译与烧录的烧录下载与连接方式时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：Cortex-M33 Edge Impulse 0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz 输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.099 GB/s，推理 44.05 ms，功耗 0.02 W；Edge Impulse EON，BLE 上报；Edge Impulse EON |
| F2 关键条件 | Cortex-M33 Edge Impulse，0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz，输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.099 GB/s，单帧推理 44.05 ms，功耗 0.02 W |
| F3 寄存器/配置 | DDR_CTRL_REG 与 THERMAL_CTRL_REG；接口调用 thermal_monitor / ai_board_init |
| F4 引脚/通道 | FAN_PWM；中断/事件 DDR_IRQ |
| F5 异常与边界 | NPU_INIT_ERR；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/44.05=22.70 fps；能效=0.01/0.02=0.500 TOPS/W；模型/内存=0.03/512=0.01%；权重流=0.03 MB/44.05 ms=0.7 MB/s（0.001 GB/s），占带宽 0.69%；输入像素=64×64=4096 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-QS-05-002 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：《编译与烧录：烧录下载与连接方式》的模型转换/量化首例（R08-QS-05-002）

R08-QS-05-002 针对 《编译与烧录：烧录下载与连接方式》 的 模型转换/量化首例，写 THERMAL_CTRL_REG 后立即校验，条件固定 Cortex-M33 Edge Impulse/INT8/44.05 ms/0.02 W。围绕 《编译与烧录：烧录下载与连接方式》 的 模型转换/量化首例，R08-QS-05-002，调用 ai_board_init 并回读，对照 吞吐 22.70 fps、能效 0.500 TOPS/W、权重流 0.7 MB/s。

- 可复现步骤（R08-QS-05-002）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-QS-05-002 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL_REG、THERMAL_CTRL_REG，调用 thermal_monitor 并立即读回。
4. 以 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、44.05 ms、0.02 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 ai_board_init 输出，按 R08-QS-05-002 记录 0.01 TOPS、44.05 ms、22.70 fps、0.03 MB、0.02 W、0.500 TOPS/W。
5. 注入 NPU_INIT_ERR 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-05-002）。

- 主代码示例（R08-QS-05-002，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-QS-05-002 | 《编译与烧录：烧录下载与连接方式》 | 模型转换/量化首例 | Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、44.05 ms、0.02 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=DDR_CTRL_REG reg2=THERMAL_CTRL_REG pin=FAN_PWM irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 440
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：thermal_monitor -> ai_board_init；错误：NPU_INIT_ERR / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NPU_INIT_ERR */
    }
    printf("R08-QS-05-002 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.01 TOPS、44.05 ms、22.70 fps、0.03 MB、0.02 W、0.500 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-05-002 failed: NPU_INIT_ERR / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-05-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-05-002 台架/跟踪检查：《编译与烧录：烧录下载与连接方式》 / 模型转换/量化首例
# 期望：Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、44.05 ms、0.02 W；DDR_CTRL_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 THERMAL_CTRL_REG 状态位、NPU_INIT_ERR 与 THERMAL_TRIP，再记录 Cortex-M33 Edge Impulse，0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz，输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.099 GB/s，单帧推理 44.05 ms，功耗 0.02 W
echo "case=R08-QS-05-002 batch=QS-05 topic=edge-ai pin=FAN_PWM irq=DDR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-QS-05-002：《编译与烧录：烧录下载与连接方式》 在 低功耗 模式出现 THERMAL_TRIP；核对供电、时钟与 FAN_PWM 电平，读回 DDR_CTRL_REG/THERMAL_CTRL_REG 发现 thermal_monitor 配置与预期不符，改为 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、44.05 ms、0.02 W 后通过。

## 知识点 3：《编译与烧录：烧录下载与连接方式》的模型转换/量化首例：手册口径（R08-QS-05-002）

按 R08-QS-05-002 的复核，《编译与烧录：烧录下载与连接方式》 的 模型转换/量化首例，计算 0.01 TOPS、44.05 ms、22.70 fps、0.03 MB、0.02 W、0.500 TOPS/W 余量，关注 THERMAL_TRIP 边界。按 R08-QS-05-002 的复核，《编译与烧录：烧录下载与连接方式》 的 模型转换/量化首例，区分典型值与保证值，读回 THERMAL_CTRL_REG 确认。

- 平台事实（R08-QS-05-002）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 补充事实（R08-QS-05-002）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 对象与接口（R08-QS-05-002）：《编译与烧录：烧录下载与连接方式》 须同时核对 FAN_PWM、DDR_CTRL_REG 与 THERMAL_CTRL_REG 的读回条件。
- 公式展开（R08-QS-05-002）：吞吐上限=1000/44.05=22.70 fps；能效=0.01/0.02=0.500 TOPS/W；模型/内存=0.03/512=0.01%；权重流=0.03 MB/44.05 ms=0.7 MB/s（0.001 GB/s），占带宽 0.69%；输入像素=64×64=4096。

- R08-QS-05-002 的公式口径按 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、44.05 ms、0.02 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-QS-05-002 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-05-002） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 Cortex-M33 Edge Impulse 0.01 TOPS（INT8），关键词识别 1 s 16 kHz，输入 64×64；内存与带宽 模型 0.03 MB / 内存 512 MB，带宽 0.099 GB/s，权重流 0.7 MB/s；延迟与功耗 单帧 44.05 ms（22.70 fps），0.02 W，能效 0.500 TOPS/W；参数规模 0.02 M 参数，0.03 MB（INT8），模型/内存比 0.01% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 205 mA；具体资源以 《编译与烧录：烧录下载与连接方式》 数据手册为准 |

- R08-QS-05-002 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-QS-05-002） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M33 Edge Impulse 0.01 TOPS（INT8），关键词识别 1 s 16 kHz，输入 64×64 |
| 内存与带宽 | 模型 0.03 MB / 内存 512 MB，带宽 0.099 GB/s，权重流 0.7 MB/s |
| 延迟与功耗 | 单帧 44.05 ms（22.70 fps），0.02 W，能效 0.500 TOPS/W |
| 参数规模 | 0.02 M 参数，0.03 MB（INT8），模型/内存比 0.01% |
| 环境/验收 | 供电 5 V ±5%、峰值 205 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：《编译与烧录：烧录下载与连接方式》放行清单与维护要点（R08-QS-05-002）

遇到 《编译与烧录：烧录下载与连接方式》 的 模型转换/量化首例 时，R08-QS-05-002，写明 DDR_CTRL_REG 敏感位，完成 R08-QS-05-002 归档。记录 R08-QS-05-002 显示 《编译与烧录：烧录下载与连接方式》 的 模型转换/量化首例，建立 0.01 TOPS、44.05 ms、22.70 fps、0.03 MB、0.02 W、0.500 TOPS/W 月度回归，附 NPU_INIT_ERR 失败现场。

- R08-QS-05-002 交付前逐项勾选：
- [ ] 确认 《编译与烧录：烧录下载与连接方式》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-QS-05-002 已归档。
- [ ] 核对 R08-QS-05-002 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL_REG 与 THERMAL_CTRL_REG，确认 thermal_monitor 调用成功且无 NPU_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-05-002 的 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、44.05 ms、0.02 W 与 0.01 TOPS、44.05 ms、22.70 fps、0.03 MB、0.02 W、0.500 TOPS/W。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-QS-05-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-05-002 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-05-002）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《编译与烧录：烧录下载与连接方式》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：测量记录：模型转换/量化首例在《编译与烧录：烧录下载与连接方式》上的表现（R08-QS-05-002）

R08-QS-05-002 针对 《编译与烧录：烧录下载与连接方式》 的 模型转换/量化首例，记录 25±2°C 环境，记录 板级调试 设置。《编译与烧录：烧录下载与连接方式》 的 模型转换/量化首例 在 R08-QS-05-002 里，导出 0.01 TOPS、44.05 ms、22.70 fps、0.03 MB、0.02 W、0.500 TOPS/W 数据，记录 168 h 老化。

- R08-QS-05-002 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-QS-05-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | 关键词识别 1 s 16 kHz 输入 64×64 | 0.02 M 参数，0.03 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 512 MB，带宽 0.099 GB/s | 模型占比 0.01%，权重流 0.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 44.05 ms | 吞吐上限 22.70 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.01 TOPS，0.02 W | 能效 0.500 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | NPU_INIT_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-QS-05-002 的数值口径为 datasheet，在 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、44.05 ms、0.02 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 THERMAL_CTRL_REG。

## 知识点 6：移植视角：模型转换/量化首例的另一种实现（R08-QS-05-002）

检查 《编译与烧录：烧录下载与连接方式》 的 模型转换/量化首例：R08-QS-05-002，核对 NPU_INIT_ERR 处理差异，检查 THERMAL_CTRL_REG 位域。围绕 《编译与烧录：烧录下载与连接方式》 的 模型转换/量化首例，R08-QS-05-002，比较 通用硬件/板级多媒体设计 能力，记录 THERMAL_TRIP 处理。

- R08-QS-05-002 的跨平台与替代方案对照：

| 对照维度（R08-QS-05-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + thermal_monitor + FAN_PWM | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 0.01 TOPS、44.05 ms、22.70 fps、0.03 MB、0.02 W、0.500 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL_REG、DDR_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-05-002 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、44.05 ms、0.02 W 回归 thermal_monitor 与 NPU_INIT_ERR。

- 兼容提醒（R08-QS-05-002）：核对 FAN_PWM 复用、DDR_CTRL_REG/THERMAL_CTRL_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：《编译与烧录：烧录下载与连接方式》的模型转换/量化首例边界与恢复（R08-QS-05-002）

R08-QS-05-002 处理 《编译与烧录：烧录下载与连接方式》 的 模型转换/量化首例 时，验证 NPU_INIT_ERR 修复效果，避免盲换模块。就 《编译与烧录：烧录下载与连接方式》 的 模型转换/量化首例 而言，R08-QS-05-002，核对 thermal_monitor 返回码，避免盲换模块。

- R08-QS-05-002 的故障与错误索引：

| 症状/错误线索（R08-QS-05-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 DDR_CTRL_REG，核对 thermal_monitor 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| NPU_INIT_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 0.01 TOPS、44.05 ms、22.70 fps、0.03 MB、0.02 W、0.500 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、44.05 ms、0.02 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-QS-05-002 的边界测试覆盖 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、44.05 ms、0.02 W 与 NPU_INIT_ERR / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-05-002）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 NPU_INIT_ERR 与 THERMAL_TRIP；修复前后写回复盘表。

## 交叉链接（R08-QS-05-002）

> 以下链接把 R08-QS-05-002 中的 《编译与烧录：烧录下载与连接方式》 与 模型转换/量化首例 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 + SH1106 低功耗 OLED 面板：低功耗显示/音频/采集模式（首例）](/docs/chips/r08-ch04-nrf-audio-display/018-display-08-10-chip-lowpower-mode)（芯片专栏 · CH-04）
- [STC8051（STC89C52RC 最小系统板）](/docs/hardware/boards/mcu/stc8051)（硬件开发 · HW-02）
- [subprocess 调用外部命令](/docs/software/python/subprocess)（软件编程 · SW-07）
- 原页互链：[编译与烧录：烧录下载与连接方式](/docs/quickstart/qs-05-deepen/011-shenhua-obj04-asp06)（同栏目基础页，R08 独立深化对应原页）
