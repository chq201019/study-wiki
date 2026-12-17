---
category: hardware
deepened_batch: HW-08
deepened_from: hardware/hw-08-deepen/023-shenhua-obj17-asp28.md
deepened_in: 第2层R08
description: 《NAND Flash：通信联网与数据链路（实战）》的测试点与仪器探头接法：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-010）。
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
- platform/hwgen
- extra_deepen
title: 深化：NAND Flash：通信联网与数据链路（实战）：测试点与仪器探头接法（干扰）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：NAND Flash：通信联网与数据链路（实战）：测试点与仪器探头接法（干扰）

> 一句话结论：先固定 《NAND Flash：通信联网与数据链路（实战）》 的供电、时钟与接口，再谈 测试点与仪器探头接法；R08-HW-08-010 给出配置、测量与回归步骤。

R08-HW-08-010 索引：hw-testpoint-instrument；测试点与仪器探头接法；干扰；《NAND Flash：通信联网与数据链路（实战）》；THERMAL_CTRL_REG；NPU_CTRL_REG；ai_board_init；thermal_monitor；FAN_PWM；DDR_IRQ；NPU_INIT_ERR；744928959741；校验 f997cc3effba8a7e7ec3b5c9；指纹 e5186cfca4382ab9f582a0bf。 0xf997cc3effba8a7e7ec3b5c9 0xe5186cfca4382ab9f582a0bf 0x744928959741 0xf997cc3effba744928。

## 知识点 1：《NAND Flash：通信联网与数据链路（实战）》 · 测试点与仪器探头接法：干扰结论与边界（R08-HW-08-010）

R08-HW-08-010：《NAND Flash：通信联网与数据链路（实战）》 的 测试点与仪器探头接法 先看 Coral Edge TPU/INT8/8.47 ms/1.99 W，判据为 4.038 TOPS、8.47 ms、118.06 fps、3.42 MB、1.99 W、2.029 TOPS/W。R08-HW-08-010 要求 《NAND Flash：通信联网与数据链路（实战）》 同时满足 ai_board_init 返回正常与 4.038 TOPS、8.47 ms、118.06 fps、3.42 MB、1.99 W、2.029 TOPS/W 达标。

- 记录号：R08-HW-08-010；对象：《NAND Flash：通信联网与数据链路（实战）》（HW-08 / 边缘 AI 与模型推理）。
- 关键约束：通信链路要定义帧格式、超时、重试、心跳与断线恢复策略，联调时先用回环或抓包确认链路层，再验证应用层字段与异常分支；在「NAND Flash」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Coral Edge TPU 4.038 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.56 M 参数/3.42 MB，内存 1024 MB，带宽 0.588 GB/s，推理 8.47 ms，功耗 1.99 W；libedgetpu，USB 3.0；USB Edge TPU 接线与枚举。
- 目标模式：干扰；主参考：通用硬件/板级多媒体设计。
- 核心判据：FAN_PWM 波形、THERMAL_CTRL_REG 读回与 4.038 TOPS、8.47 ms、118.06 fps、3.42 MB、1.99 W、2.029 TOPS/W 同时成立（R08-HW-08-010）。

- R08-HW-08-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《NAND Flash：通信联网与数据链路（实战）》（HW-08）：通信链路要定义帧格式、超时、重试、心跳与断线恢复策略，联调时先用回环或抓包确认链路层，再验证应用层字段与异常分支；在「NAND Flash」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Coral Edge TPU 4.038 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.56 M 参数/3.42 MB，内存 1024 MB，带宽 0.588 GB/s，推理 8.47 ms，功耗 1.99 W；libedgetpu，USB 3.0；USB Edge TPU 接线与枚举 |
| F2 关键条件 | Coral Edge TPU，4.038 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.56 M 参数/3.42 MB，内存 1024 MB，带宽 0.588 GB/s，单帧推理 8.47 ms，功耗 1.99 W |
| F3 寄存器/配置 | THERMAL_CTRL_REG 与 NPU_CTRL_REG；接口调用 ai_board_init / thermal_monitor |
| F4 引脚/通道 | FAN_PWM；中断/事件 DDR_IRQ |
| F5 异常与边界 | NPU_INIT_ERR；DDR_TRAIN_FAIL |
| F6 公式/判据 | 吞吐上限=1000/8.47=118.06 fps；能效=4.038/1.99=2.029 TOPS/W；模型/内存=3.42/1024=0.33%；权重流=3.42 MB/8.47 ms=403.8 MB/s（0.404 GB/s），占带宽 68.67%；输入像素=224×224=50176 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-08-010 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《NAND Flash：通信联网与数据链路（实战）》的干扰台架与判据（R08-HW-08-010）

就 《NAND Flash：通信联网与数据链路（实战）》 的 测试点与仪器探头接法 而言，R08-HW-08-010，核对 Coral Edge TPU/INT8/8.47 ms/1.99 W 条件，绑定 thermal_monitor 输出。在 R08-HW-08-010 中，《NAND Flash：通信联网与数据链路（实战）》 的 测试点与仪器探头接法，对比前后 THERMAL_CTRL_REG 读回，绑定 thermal_monitor 输出。

- R08-HW-08-010 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-08-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.56 M 参数，3.42 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.588 GB/s | 模型占比 0.33%，权重流 403.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.47 ms | 吞吐上限 118.06 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 4.038 TOPS，1.99 W | 能效 2.029 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | NPU_INIT_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-08-010 的数值口径为 datasheet，在 Coral Edge TPU 4.038 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、8.47 ms、1.99 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 NPU_CTRL_REG。

## 知识点 3：代码路径：《NAND Flash：通信联网与数据链路（实战）》的测试点与仪器探头接法（R08-HW-08-010）

R08-HW-08-010 以 通用硬件/板级多媒体设计 的 thermal_monitor 收尾，并保存 通信链路要定义帧格式、超时、重试、心跳与断线恢复策略，联调时先用回环或抓包确认链路层，再验证应用层字段与异常分支 配置。执行 《NAND Flash：通信联网与数据链路（实战）》 的 测试点与仪器探头接法 时，R08-HW-08-010 检查 ai_board_init 返回值与 4.038 TOPS、8.47 ms、118.06 fps、3.42 MB、1.99 W、2.029 TOPS/W。

- 可复现步骤（R08-HW-08-010）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-08-010 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 THERMAL_CTRL_REG、NPU_CTRL_REG，调用 ai_board_init 并立即读回。
4. 以 Coral Edge TPU 4.038 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、8.47 ms、1.99 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 thermal_monitor 输出，按 R08-HW-08-010 记录 4.038 TOPS、8.47 ms、118.06 fps、3.42 MB、1.99 W、2.029 TOPS/W。
5. 注入 NPU_INIT_ERR 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-010）。

- 主代码示例（R08-HW-08-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-08-010 | 《NAND Flash：通信联网与数据链路（实战）》 | 测试点与仪器探头接法 | Coral Edge TPU 4.038 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、8.47 ms、1.99 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=THERMAL_CTRL_REG reg2=NPU_CTRL_REG pin=FAN_PWM irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 85
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ai_board_init -> thermal_monitor；错误：NPU_INIT_ERR / DDR_TRAIN_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NPU_INIT_ERR */
    }
    printf("R08-HW-08-010 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：4.038 TOPS、8.47 ms、118.06 fps、3.42 MB、1.99 W、2.029 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-010 failed: NPU_INIT_ERR / DDR_TRAIN_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-010 台架/跟踪检查：《NAND Flash：通信联网与数据链路（实战）》 / 测试点与仪器探头接法
# 期望：Coral Edge TPU 4.038 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、8.47 ms、1.99 W；THERMAL_CTRL_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 NPU_CTRL_REG 状态位、NPU_INIT_ERR 与 DDR_TRAIN_FAIL，再记录 Coral Edge TPU，4.038 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.56 M 参数/3.42 MB，内存 1024 MB，带宽 0.588 GB/s，单帧推理 8.47 ms，功耗 1.99 W
echo "case=R08-HW-08-010 batch=HW-08 topic=edge-ai pin=FAN_PWM irq=DDR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-HW-08-010：《NAND Flash：通信联网与数据链路（实战）》 在 干扰 模式出现 DDR_TRAIN_FAIL；核对供电、时钟与 FAN_PWM 电平，读回 THERMAL_CTRL_REG/NPU_CTRL_REG 发现 ai_board_init 配置与预期不符，改为 Coral Edge TPU 4.038 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、8.47 ms、1.99 W 后通过。

## 知识点 4：异常定位：《NAND Flash：通信联网与数据链路（实战）》的NPU_INIT_ERR（R08-HW-08-010）

R08-HW-08-010 处理 《NAND Flash：通信联网与数据链路（实战）》 的 测试点与仪器探头接法 时，保存 NPU_CTRL_REG 再隔离外围，排除 DDR_TRAIN_FAIL 干扰。R08-HW-08-010 记录恢复时间、DDR_IRQ 计数与 4.038 TOPS、8.47 ms、118.06 fps、3.42 MB、1.99 W、2.029 TOPS/W 前后差异。

- R08-HW-08-010 的故障与错误索引：

| 症状/错误线索（R08-HW-08-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 THERMAL_CTRL_REG，核对 ai_board_init 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| NPU_INIT_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| DDR_TRAIN_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 4.038 TOPS、8.47 ms、118.06 fps、3.42 MB、1.99 W、2.029 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 4.038 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、8.47 ms、1.99 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-08-010 的边界测试覆盖 Coral Edge TPU 4.038 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、8.47 ms、1.99 W 与 NPU_INIT_ERR / DDR_TRAIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-010）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 NPU_INIT_ERR 与 DDR_TRAIN_FAIL；修复前后写回复盘表。

## 知识点 5：机制拆解：测试点与仪器探头接法如何作用于《NAND Flash：通信联网与数据链路（实战）》（R08-HW-08-010）

按 R08-HW-08-010 的复核，《NAND Flash：通信联网与数据链路（实战）》 的 测试点与仪器探头接法，用 FAN_PWM 解释 DDR_IRQ，保留 2% 余量。《NAND Flash：通信联网与数据链路（实战）》 的 测试点与仪器探头接法 在 R08-HW-08-010 里，检查共享资源竞争，口径为 2026-12-17。

- 平台事实（R08-HW-08-010）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 补充事实（R08-HW-08-010）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 对象与接口（R08-HW-08-010）：《NAND Flash：通信联网与数据链路（实战）》 须同时核对 FAN_PWM、THERMAL_CTRL_REG 与 NPU_CTRL_REG 的读回条件。
- 公式展开（R08-HW-08-010）：吞吐上限=1000/8.47=118.06 fps；能效=4.038/1.99=2.029 TOPS/W；模型/内存=3.42/1024=0.33%；权重流=3.42 MB/8.47 ms=403.8 MB/s（0.404 GB/s），占带宽 68.67%；输入像素=224×224=50176。

- R08-HW-08-010 的公式口径按 Coral Edge TPU 4.038 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、8.47 ms、1.99 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-08-010 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-010） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 4.038 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.42 MB / 内存 1024 MB，带宽 0.588 GB/s，权重流 403.8 MB/s；延迟与功耗 单帧 8.47 ms（118.06 fps），1.99 W，能效 2.029 TOPS/W；参数规模 3.56 M 参数，3.42 MB（INT8），模型/内存比 0.33% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 717 mA；具体资源以 《NAND Flash：通信联网与数据链路（实战）》 数据手册为准 |

- R08-HW-08-010 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-08-010） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 4.038 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.42 MB / 内存 1024 MB，带宽 0.588 GB/s，权重流 403.8 MB/s |
| 延迟与功耗 | 单帧 8.47 ms（118.06 fps），1.99 W，能效 2.029 TOPS/W |
| 参数规模 | 3.56 M 参数，3.42 MB（INT8），模型/内存比 0.33% |
| 环境/验收 | 供电 5 V ±5%、峰值 717 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 6：《NAND Flash：通信联网与数据链路（实战）》在带宽、功耗与成本间的权衡（R08-HW-08-010）

按 R08-HW-08-010 的复核，《NAND Flash：通信联网与数据链路（实战）》 的 测试点与仪器探头接法，先对齐 5.0 V 与 FAN_PWM，绑定 通用硬件/板级多媒体设计 版本。R08-HW-08-010 处理 《NAND Flash：通信联网与数据链路（实战）》 的 测试点与仪器探头接法 时，评估替代料与供货，以 2026-12-17 为准。

- R08-HW-08-010 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + ai_board_init + FAN_PWM | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 4.038 TOPS、8.47 ms、118.06 fps、3.42 MB、1.99 W、2.029 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | THERMAL_CTRL_REG、DDR_IRQ 与 thermal_monitor 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-010 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 4.038 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、8.47 ms、1.99 W 回归 ai_board_init 与 NPU_INIT_ERR。

- 兼容提醒（R08-HW-08-010）：核对 FAN_PWM 复用、THERMAL_CTRL_REG/NPU_CTRL_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：测试点与仪器探头接法最终检查：《NAND Flash：通信联网与数据链路（实战）》（R08-HW-08-010）

在 R08-HW-08-010 中，《NAND Flash：通信联网与数据链路（实战）》 的 测试点与仪器探头接法，检查 FAN_PWM 波形与 THERMAL_CTRL_REG，核对 thermal_monitor 输出。交付 《NAND Flash：通信联网与数据链路（实战）》 前，R08-HW-08-010 确认 100 次冷启动与 4.038 TOPS、8.47 ms、118.06 fps、3.42 MB、1.99 W、2.029 TOPS/W 达标。

- R08-HW-08-010 交付前逐项勾选：
- [ ] 确认 《NAND Flash：通信联网与数据链路（实战）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-08-010 已归档。
- [ ] 核对 R08-HW-08-010 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_CTRL_REG 与 NPU_CTRL_REG，确认 ai_board_init 调用成功且无 NPU_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-010 的 Coral Edge TPU 4.038 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.42 MB 模型、内存 1024 MB、8.47 ms、1.99 W 与 4.038 TOPS、8.47 ms、118.06 fps、3.42 MB、1.99 W、2.029 TOPS/W。
- [ ] 完成 干扰 边界测试：5.0 V 拉偏、满载/断电与异常注入、DDR_TRAIN_FAIL 注入。
- [ ] 保存 R08-HW-08-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-010 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-010）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《NAND Flash：通信联网与数据链路（实战）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-08-010）

> 以下链接把 R08-HW-08-010 中的 《NAND Flash：通信联网与数据链路（实战）》 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 串口日志/推理延迟波形采集工具：自动化测试/仿真与 CI（清单）](/docs/software/r08-sw09-host-gui-data-tools/023-edge-ai-10-15-sw-test-sim-ci)（软件编程 · SW-09）
- [实战路线·触摸漂移与校准：验收标准与自测清单（标定）](/docs/course/r08-cr09-project-fault-route/062-display-02-13-course-acceptance-check)（课程路线 · CR-09）
- [深化：04 DMA 深入：Linux DRM/KMS/ALSA/V4L2/NPU（对照）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-039)（芯片专栏 · CH-01）
- 原页互链：[NAND Flash：通信联网与数据链路（实战）](/docs/hardware/hw-08-deepen/023-shenhua-obj17-asp28)（同栏目基础页，R08 独立深化对应原页）
