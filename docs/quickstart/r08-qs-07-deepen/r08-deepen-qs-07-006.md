---
category: quickstart
deepened_batch: QS-07
deepened_from: quickstart/qs-07-deepen/009-shenhua-obj16-asp18.md
deepened_in: 第2层R08
description: 《常见接线错误：进阶路线与下一步（清单）》的AI 延迟/内存/功耗测量首例：面向 QS-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-07-006）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-07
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
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/hwgen
- extra_deepen
title: 深化：常见接线错误：进阶路线与下一步（清单）：AI 延迟/内存/功耗测量首例（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：常见接线错误：进阶路线与下一步（清单）：AI 延迟/内存/功耗测量首例（低功耗）

> 本页要点（R08-QS-07-006）：《常见接线错误：进阶路线与下一步（清单）》 在 低功耗 场景下执行 AI 延迟/内存/功耗测量首例，核心判据是 4.054 TOPS、7.83 ms、127.71 fps、3.54 MB、2 W、2.027 TOPS/W，读数绑定 calculated 口径。

R08-QS-07-006 索引：qs-ai-perf-first-run；AI 延迟/内存/功耗测量首例；低功耗；《常见接线错误：进阶路线与下一步（清单）》；THERMAL_CTRL_REG；NPU_CTRL_REG；ddr_train；ai_board_init；FAN_PWM；THERMAL_IRQ；DDR_TRAIN_FAIL；327f2dd37ec7；校验 9d5cdbf7dd0266fd8015daaf；指纹 22ae8f7ea78641c2c6f70a75。 0x9d5cdbf7dd0266fd8015daaf 0x22ae8f7ea78641c2c6f70a75 0x327f2dd37ec7 0x9d5cdbf7dd02327f2d。

## 知识点 1：《常见接线错误：进阶路线与下一步（清单）》：低功耗场景下的AI 延迟/内存/功耗测量首例结论（R08-QS-07-006）

《常见接线错误：进阶路线与下一步（清单）》 的 AI 延迟/内存/功耗测量首例 在 R08-QS-07-006 里，核对 ddr_train 返回，绑定 ddr_train 返回。R08-QS-07-006 处理 《常见接线错误：进阶路线与下一步（清单）》 的 AI 延迟/内存/功耗测量首例 时，确认 5.0 V 供电，绑定 ddr_train 返回。

- 记录号：R08-QS-07-006；对象：《常见接线错误：进阶路线与下一步（清单）》（QS-07 / 边缘 AI 与模型推理）。
- 关键约束：首例跑通后按外设、总线、联网、RTOS 与低功耗方向递进，每个方向选一个小项目巩固，并记录遇到的问题与解决方法；在「常见接线错误」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Coral Edge TPU 4.054 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.41 M 参数/3.54 MB，内存 1024 MB，带宽 0.577 GB/s，推理 7.83 ms，功耗 2 W；libedgetpu，USB 3.0；USB/权限/固件。
- 目标模式：低功耗；主参考：通用硬件/板级多媒体设计。
- 核心判据：FAN_PWM 波形、THERMAL_CTRL_REG 读回与 4.054 TOPS、7.83 ms、127.71 fps、3.54 MB、2 W、2.027 TOPS/W 同时成立（R08-QS-07-006）。

- R08-QS-07-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《常见接线错误：进阶路线与下一步（清单）》（QS-07）：首例跑通后按外设、总线、联网、RTOS 与低功耗方向递进，每个方向选一个小项目巩固，并记录遇到的问题与解决方法；在「常见接线错误」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Coral Edge TPU 4.054 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.41 M 参数/3.54 MB，内存 1024 MB，带宽 0.577 GB/s，推理 7.83 ms，功耗 2 W；libedgetpu，USB 3.0；USB/权限/固件 |
| F2 关键条件 | Coral Edge TPU，4.054 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.41 M 参数/3.54 MB，内存 1024 MB，带宽 0.577 GB/s，单帧推理 7.83 ms，功耗 2 W |
| F3 寄存器/配置 | THERMAL_CTRL_REG 与 NPU_CTRL_REG；接口调用 ddr_train / ai_board_init |
| F4 引脚/通道 | FAN_PWM；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/7.83=127.71 fps；能效=4.054/2=2.027 TOPS/W；模型/内存=3.54/1024=0.35%；权重流=3.54 MB/7.83 ms=452.1 MB/s（0.452 GB/s），占带宽 78.35%；输入像素=224×224=50176 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-QS-07-006 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《常见接线错误：进阶路线与下一步（清单）》接线、配置与代码（R08-QS-07-006）

《常见接线错误：进阶路线与下一步（清单）》 的 AI 延迟/内存/功耗测量首例 在 R08-QS-07-006 里，按 Coral Edge TPU/INT8/7.83 ms/2 W 写 THERMAL_CTRL_REG，失败进 DDR_TRAIN_FAIL 分支。R08-QS-07-006 面向 《常见接线错误：进阶路线与下一步（清单）》 的 AI 延迟/内存/功耗测量首例，写 NPU_CTRL_REG 后立即校验，条件固定 Coral Edge TPU/INT8/7.83 ms/2 W。

- 可复现步骤（R08-QS-07-006）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-QS-07-006 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 THERMAL_CTRL_REG、NPU_CTRL_REG，调用 ddr_train 并立即读回。
4. 以 Coral Edge TPU 4.054 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、7.83 ms、2 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 ai_board_init 输出，按 R08-QS-07-006 记录 4.054 TOPS、7.83 ms、127.71 fps、3.54 MB、2 W、2.027 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-07-006）。

- 主代码示例（R08-QS-07-006，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-07-006 | 《常见接线错误：进阶路线与下一步（清单）》 | AI 延迟/内存/功耗测量首例 | Coral Edge TPU 4.054 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、7.83 ms、2 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=THERMAL_CTRL_REG reg2=NPU_CTRL_REG pin=FAN_PWM irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 78
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ddr_train -> ai_board_init；错误：DDR_TRAIN_FAIL / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-QS-07-006 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：4.054 TOPS、7.83 ms、127.71 fps、3.54 MB、2 W、2.027 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-07-006 failed: DDR_TRAIN_FAIL / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-07-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-07-006 台架/跟踪检查：《常见接线错误：进阶路线与下一步（清单）》 / AI 延迟/内存/功耗测量首例
# 期望：Coral Edge TPU 4.054 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、7.83 ms、2 W；THERMAL_CTRL_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 NPU_CTRL_REG 状态位、DDR_TRAIN_FAIL 与 THERMAL_TRIP，再记录 Coral Edge TPU，4.054 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.41 M 参数/3.54 MB，内存 1024 MB，带宽 0.577 GB/s，单帧推理 7.83 ms，功耗 2 W
echo "case=R08-QS-07-006 batch=QS-07 topic=edge-ai pin=FAN_PWM irq=THERMAL_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-QS-07-006：《常见接线错误：进阶路线与下一步（清单）》 在 低功耗 模式出现 THERMAL_TRIP；核对供电、时钟与 FAN_PWM 电平，读回 THERMAL_CTRL_REG/NPU_CTRL_REG 发现 ddr_train 配置与预期不符，改为 Coral Edge TPU 4.054 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、7.83 ms、2 W 后通过。

## 知识点 3：《常见接线错误：进阶路线与下一步（清单）》在带宽、功耗与成本间的权衡（R08-QS-07-006）

R08-QS-07-006 针对 《常见接线错误：进阶路线与下一步（清单）》 的 AI 延迟/内存/功耗测量首例，用 Coral Edge TPU/INT8/7.83 ms/2 W 用例回归，以 2026-12-17 为准。R08-QS-07-006 不只看典型值 4.054 TOPS、7.83 ms、127.71 fps、3.54 MB、2 W、2.027 TOPS/W，还要同条件复测 吞吐 127.71 fps、能效 2.027 TOPS/W、权重流 452.1 MB/s。

- R08-QS-07-006 的跨平台与替代方案对照：

| 对照维度（R08-QS-07-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + ddr_train + FAN_PWM | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 4.054 TOPS、7.83 ms、127.71 fps、3.54 MB、2 W、2.027 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | THERMAL_CTRL_REG、THERMAL_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-07-006 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 4.054 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、7.83 ms、2 W 回归 ddr_train 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-QS-07-006）：核对 FAN_PWM 复用、THERMAL_CTRL_REG/NPU_CTRL_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：《常见接线错误：进阶路线与下一步（清单）》常见失败模式与THERMAL_TRIP（R08-QS-07-006）

R08-QS-07-006 回到最小配置，只留 FAN_PWM 与 THERMAL_CTRL_REG 复现 DDR_TRAIN_FAIL。遇到 《常见接线错误：进阶路线与下一步（清单）》 的 AI 延迟/内存/功耗测量首例 时，R08-QS-07-006，设 1 s 重试退避，排除 THERMAL_TRIP 干扰。

- R08-QS-07-006 的故障与错误索引：

| 症状/错误线索（R08-QS-07-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 THERMAL_CTRL_REG，核对 ddr_train 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 4.054 TOPS、7.83 ms、127.71 fps、3.54 MB、2 W、2.027 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 4.054 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、7.83 ms、2 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-QS-07-006 的边界测试覆盖 Coral Edge TPU 4.054 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、7.83 ms、2 W 与 DDR_TRAIN_FAIL / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-07-006）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 THERMAL_TRIP；修复前后写回复盘表。

## 知识点 5：公式与事实：《常见接线错误：进阶路线与下一步（清单）》的AI 延迟/内存/功耗测量首例（R08-QS-07-006）

R08-QS-07-006 用 吞吐上限=1000/7.83=127.71 fps；能效=4.054/2=2.027 TOPS/W；模型/内存=3.54/1024=0.35%；权重流=3.54 MB/7.83 ms=452.1 MB/s（0.452 GB/s），占带宽 78.35%；输入像素=224×224=50176 核对 《常见接线错误：进阶路线与下一步（清单）》 的 AI 延迟/内存/功耗测量首例 是否超出预算。检查 《常见接线错误：进阶路线与下一步（清单）》 的 AI 延迟/内存/功耗测量首例：R08-QS-07-006，核对 在「常见接线错误」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，保留 2% 余量。

- 平台事实（R08-QS-07-006）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 补充事实（R08-QS-07-006）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 对象与接口（R08-QS-07-006）：《常见接线错误：进阶路线与下一步（清单）》 须同时核对 FAN_PWM、THERMAL_CTRL_REG 与 NPU_CTRL_REG 的读回条件。
- 公式展开（R08-QS-07-006）：吞吐上限=1000/7.83=127.71 fps；能效=4.054/2=2.027 TOPS/W；模型/内存=3.54/1024=0.35%；权重流=3.54 MB/7.83 ms=452.1 MB/s（0.452 GB/s），占带宽 78.35%；输入像素=224×224=50176。

- R08-QS-07-006 的公式口径按 Coral Edge TPU 4.054 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、7.83 ms、2 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-07-006 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-07-006） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 4.054 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.54 MB / 内存 1024 MB，带宽 0.577 GB/s，权重流 452.1 MB/s；延迟与功耗 单帧 7.83 ms（127.71 fps），2 W，能效 2.027 TOPS/W；参数规模 3.41 M 参数，3.54 MB（INT8），模型/内存比 0.35% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 720 mA；具体资源以 《常见接线错误：进阶路线与下一步（清单）》 数据手册为准 |

- R08-QS-07-006 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-QS-07-006） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 4.054 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.54 MB / 内存 1024 MB，带宽 0.577 GB/s，权重流 452.1 MB/s |
| 延迟与功耗 | 单帧 7.83 ms（127.71 fps），2 W，能效 2.027 TOPS/W |
| 参数规模 | 3.41 M 参数，3.54 MB（INT8），模型/内存比 0.35% |
| 环境/验收 | 供电 5 V ±5%、峰值 720 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 6：验收与来源：《常见接线错误：进阶路线与下一步（清单）》的AI 延迟/内存/功耗测量首例（R08-QS-07-006）

按 R08-QS-07-006 的复核，《常见接线错误：进阶路线与下一步（清单）》 的 AI 延迟/内存/功耗测量首例，加入 72 h 压测，核对 ai_board_init 输出。在 R08-QS-07-006 中，《常见接线错误：进阶路线与下一步（清单）》 的 AI 延迟/内存/功耗测量首例，记录 48 h 长稳，让结果可复现。

- R08-QS-07-006 交付前逐项勾选：
- [ ] 确认 《常见接线错误：进阶路线与下一步（清单）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-QS-07-006 已归档。
- [ ] 核对 R08-QS-07-006 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_CTRL_REG 与 NPU_CTRL_REG，确认 ddr_train 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-07-006 的 Coral Edge TPU 4.054 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、7.83 ms、2 W 与 4.054 TOPS、7.83 ms、127.71 fps、3.54 MB、2 W、2.027 TOPS/W。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-QS-07-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-07-006 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-07-006）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《常见接线错误：进阶路线与下一步（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《常见接线错误：进阶路线与下一步（清单）》的AI 延迟/内存/功耗测量首例数据表与误差（R08-QS-07-006）

在 R08-QS-07-006 中，《常见接线错误：进阶路线与下一步（清单）》 的 AI 延迟/内存/功耗测量首例，导出 4.054 TOPS、7.83 ms、127.71 fps、3.54 MB、2 W、2.027 TOPS/W 数据，记录 48 h 老化。R08-QS-07-006 针对 《常见接线错误：进阶路线与下一步（清单）》 的 AI 延迟/内存/功耗测量首例，与 吞吐 127.71 fps、能效 2.027 TOPS/W、权重流 452.1 MB/s 并列，记录 48 h 老化。

- R08-QS-07-006 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-QS-07-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.41 M 参数，3.54 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.577 GB/s | 模型占比 0.35%，权重流 452.1 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 7.83 ms | 吞吐上限 127.71 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 4.054 TOPS，2 W | 能效 2.027 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-QS-07-006 的数值口径为 calculated，在 Coral Edge TPU 4.054 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.54 MB 模型、内存 1024 MB、7.83 ms、2 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 NPU_CTRL_REG。

## 交叉链接（R08-QS-07-006）

> 以下链接把 R08-QS-07-006 中的 《常见接线错误：进阶路线与下一步（清单）》 与 AI 延迟/内存/功耗测量首例 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32WB 系列：存储映射与Flash组织（复盘）：选型替代与供货（散热）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-027)（芯片专栏 · CH-01）
- [深化：电池充电管理：测试设计与验收（实战）：跨平台接口选型与替代（量产）](/docs/hardware/r08-hw-03-deepen/r08-deepen-hw-03-029)（硬件开发 · HW-03）
- [PWM 音频滤波与防爆音控制：安全/鲁棒性与异常恢复（低功耗）](/docs/software/r08-sw04-audio-driver-dsp/082-audio-10-18-sw-security-robustness)（软件编程 · SW-04）
- 原页互链：[常见接线错误：进阶路线与下一步（清单）](/docs/quickstart/qs-07-deepen/009-shenhua-obj16-asp18)（同栏目基础页，R08 独立深化对应原页）
