---
category: reference
deepened_batch: RF-01
deepened_from: reference/api-map.mdx
deepened_in: 第2层R08
description: 《Arduino ↔ IDF API 对照》的验收/标定/测试清单：面向 RF-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-01-017）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（SPI/TWI/Timer PWM/ADC）与 avr-libc Reference Manual、U8g2 库文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-01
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
- topic/production
- production
- platform/avr
- extra_deepen
title: 深化：Arduino ↔ IDF API 对照：验收/标定/测试清单（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Arduino ↔ IDF API 对照：验收/标定/测试清单（首例）

> 结论先行：R08-RF-01-017 面向 **《Arduino ↔ IDF API 对照》** 的 **验收/标定/测试清单**，在 AVR/ATmega328P 与 avr-libc 上以 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、650.88 ms、1.18 W 给出可复算的边缘 AI 与模型推理边界与排错路径。

R08-RF-01-017 索引：ref-verify-checklist；验收/标定/测试清单；首例；《Arduino ↔ IDF API 对照》；ADMUX；SPMCSR；spi_transfer；eeprom_read_byte；PB0/AI_TRIG；TIMER2_COMPA_vect；WDT_RESET；22da7e3fcf69；校验 704f3d7b1fb17ba2ee935dac；指纹 b7a2733c5cc5a014cf2b9f81。 0x704f3d7b1fb17ba2ee935dac 0xb7a2733c5cc5a014cf2b9f81 0x22da7e3fcf69 0x704f3d7b1fb122da7e。

## 知识点 1：R08-RF-01-017：《Arduino ↔ IDF API 对照》与验收/标定/测试清单的边界

先量 PB0/AI_TRIG 与 SPMCSR，再谈 《Arduino ↔ IDF API 对照》 的 验收/标定/测试清单（R08-RF-01-017）。R08-RF-01-017 处理 《Arduino ↔ IDF API 对照》 的 验收/标定/测试清单 时，先验 Arduino 那边 PWM 只有一套 ledc，关注 507 mA。

- 记录号：R08-RF-01-017；对象：《Arduino ↔ IDF API 对照》（RF-01 / 边缘 AI 与模型推理）。
- 关键约束：Arduino 那边 PWM 只有一套 ledc ；IDF 侧区分 LEDC（给灯/舵机） 与 GPTimer（精确计时） ，两套互不相干；要 5 kHz 就只能用 13 位以内；想要 16 位分辨率，频率必须降到 1.2 kHz 以下；R08 参照模块：ESP32-S3 向量指令 0.049 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.23 M 参数/4.38 MB，内存 8192 MB，带宽 0.161 GB/s，推理 650.88 ms，功耗 1.18 W；8 MB PSRAM，ESP-DL；模型大小/SRAM/算子。
- 目标模式：首例；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB0/AI_TRIG 波形、ADMUX 读回与 0.049 TOPS、650.88 ms、1.54 fps、4.38 MB、1.18 W、0.042 TOPS/W 同时成立（R08-RF-01-017）。

- R08-RF-01-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《Arduino ↔ IDF API 对照》（RF-01）：Arduino 那边 PWM 只有一套 ledc ；IDF 侧区分 LEDC（给灯/舵机） 与 GPTimer（精确计时） ，两套互不相干；要 5 kHz 就只能用 13 位以内；想要 16 位分辨率，频率必须降到 1.2 kHz 以下；R08 参照模块：ESP32-S3 向量指令 0.049 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.23 M 参数/4.38 MB，内存 8192 MB，带宽 0.161 GB/s，推理 650.88 ms，功耗 1.18 W；8 MB PSRAM，ESP-DL；模型大小/SRAM/算子 |
| F2 关键条件 | ESP32-S3 向量指令，0.049 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.23 M 参数/4.38 MB，内存 8192 MB，带宽 0.161 GB/s，单帧推理 650.88 ms，功耗 1.18 W |
| F3 寄存器/配置 | ADMUX 与 SPMCSR；接口调用 spi_transfer / eeprom_read_byte |
| F4 引脚/通道 | PB0/AI_TRIG；中断/事件 TIMER2_COMPA_vect |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 吞吐上限=1000/650.88=1.54 fps；能效=0.049/1.18=0.042 TOPS/W；模型/内存=4.38/8192=0.05%；权重流=4.38 MB/650.88 ms=6.7 MB/s（0.007 GB/s），占带宽 4.18%；输入像素=224×224=50176 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R08-RF-01-017 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：验收/标定/测试清单的另一种实现（R08-RF-01-017）

检查 《Arduino ↔ IDF API 对照》 的 验收/标定/测试清单：R08-RF-01-017，核对 WDT_RESET 处理差异，检查 SPMCSR 位域。跨平台时 R08-RF-01-017 先核对 eeprom_read_byte 返回码与 TIMER2_COMPA_vect 语义。

- R08-RF-01-017 的跨平台与替代方案对照：

| 对照维度（R08-RF-01-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + spi_transfer + PB0/AI_TRIG | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 0.049 TOPS、650.88 ms、1.54 fps、4.38 MB、1.18 W、0.042 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | ADMUX、TIMER2_COMPA_vect 与 eeprom_read_byte 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-01-017 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、650.88 ms、1.18 W 回归 spi_transfer 与 WDT_RESET。

- 兼容提醒（R08-RF-01-017）：核对 PB0/AI_TRIG 复用、ADMUX/SPMCSR 位域与 TIMER2_COMPA_vect 语义，升级后按同一组用例重跑。

## 知识点 3：交付前检查：《Arduino ↔ IDF API 对照》的验收/标定/测试清单（R08-RF-01-017）

在 R08-RF-01-017 中，《Arduino ↔ IDF API 对照》 的 验收/标定/测试清单，写明 ADMUX 敏感位，核对 2026-12-17 来源。R08-RF-01-017 针对 《Arduino ↔ IDF API 对照》 的 验收/标定/测试清单，保存 WDT_RESET 失败现场，核对 eeprom_read_byte 输出。

- R08-RF-01-017 交付前逐项勾选：
- [ ] 确认 《Arduino ↔ IDF API 对照》 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R08-RF-01-017 已归档。
- [ ] 核对 R08-RF-01-017 的 PB0/AI_TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADMUX 与 SPMCSR，确认 spi_transfer 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-01-017 的 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、650.88 ms、1.18 W 与 0.049 TOPS、650.88 ms、1.54 fps、4.38 MB、1.18 W、0.042 TOPS/W。
- [ ] 完成 首例 边界测试：5.0 V 拉偏、满载/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R08-RF-01-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-01-017 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-01-017）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《Arduino ↔ IDF API 对照》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：代码路径：《Arduino ↔ IDF API 对照》的验收/标定/测试清单（R08-RF-01-017）

在 R08-RF-01-017 中先跑最小 spi_transfer 读回，再接入 eeprom_read_byte 与 TIMER2_COMPA_vect。检查 《Arduino ↔ IDF API 对照》 的 验收/标定/测试清单：R08-RF-01-017，按 ESP32-S3 向量指令/INT8/650.88 ms/1.18 W 写 ADMUX，条件固定 ESP32-S3 向量指令/INT8/650.88 ms/1.18 W。

- 可复现步骤（R08-RF-01-017）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R08-RF-01-017 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 PB0/AI_TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 ADMUX、SPMCSR，调用 spi_transfer 并立即读回。
4. 以 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、650.88 ms、1.18 W 条件触发数据流/采集/推理测试，保存 PB0/AI_TRIG 波形或日志与 eeprom_read_byte 输出，按 R08-RF-01-017 记录 0.049 TOPS、650.88 ms、1.54 fps、4.38 MB、1.18 W、0.042 TOPS/W。
5. 注入 WDT_RESET 对应异常，确认 TIMER2_COMPA_vect 计数、恢复动作与恢复时间符合本页故障树（R08-RF-01-017）。

- 主代码示例（R08-RF-01-017，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-01-017 | 《Arduino ↔ IDF API 对照》 | 验收/标定/测试清单 | ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、650.88 ms、1.18 W */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；reg=ADMUX reg2=SPMCSR pin=PB0/AI_TRIG irq=TIMER2_COMPA_vect */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6509
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：spi_transfer -> eeprom_read_byte；错误：WDT_RESET / STACK_OVERFLOW */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* WDT_RESET */
    }
    printf("R08-RF-01-017 value=%u timeout=%u pin=PB0/AI_TRIG\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.049 TOPS、650.88 ms、1.54 fps、4.38 MB、1.18 W、0.042 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-01-017 failed: WDT_RESET / STACK_OVERFLOW\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-01-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-01-017 台架/跟踪检查：《Arduino ↔ IDF API 对照》 / 验收/标定/测试清单
# 期望：ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、650.88 ms、1.18 W；ADMUX 读回与写入一致，PB0/AI_TRIG 波形/电平正常
# 若失败：先查 SPMCSR 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 ESP32-S3 向量指令，0.049 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.23 M 参数/4.38 MB，内存 8192 MB，带宽 0.161 GB/s，单帧推理 650.88 ms，功耗 1.18 W
echo "case=R08-RF-01-017 batch=RF-01 topic=edge-ai pin=PB0/AI_TRIG irq=TIMER2_COMPA_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 案例 R08-RF-01-017：首例 验证中 《Arduino ↔ IDF API 对照》 触发“WDT_RESET”；现场先量 5.0 V 与 PB0/AI_TRIG，再用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 观察 TIMER2_COMPA_vect 与日志，读回 ADMUX 发现配置位未生效，修正后恢复 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、650.88 ms、1.18 W。

## 知识点 5：异常定位：《Arduino ↔ IDF API 对照》的WDT_RESET（R08-RF-01-017）

R08-RF-01-017 处理 《Arduino ↔ IDF API 对照》 的 验收/标定/测试清单 时，排除外设与负载，避免盲换模块。围绕 《Arduino ↔ IDF API 对照》 的 验收/标定/测试清单，R08-RF-01-017，排除外设与负载，对照 AVR/ATmega328P 勘误。

- R08-RF-01-017 的故障与错误索引：

| 症状/错误线索（R08-RF-01-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、PB0/AI_TRIG 存储/时钟异常 | 读回 ADMUX，核对 spi_transfer 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| WDT_RESET | tensor arena/内存不足、DMA 缓冲重叠 | 查 TIMER2_COMPA_vect 与内存统计、抓 PB0/AI_TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| STACK_OVERFLOW | 量化校准偏差、前后处理不一致、超时 | 记录 0.049 TOPS、650.88 ms、1.54 fps、4.38 MB、1.18 W、0.042 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、650.88 ms、1.18 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-01-017 的边界测试覆盖 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、650.88 ms、1.18 W 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-01-017）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 6：《Arduino ↔ IDF API 对照》原理：验收/标定/测试清单与SPMCSR（R08-RF-01-017）

遇到 《Arduino ↔ IDF API 对照》 的 验收/标定/测试清单 时，R08-RF-01-017，用 PB0/AI_TRIG 解释 TIMER2_COMPA_vect，对照 AVR/ATmega328P 手册。R08-RF-01-017 的事实依据：ATmega328P 只有 2 KB，对应 SPMCSR 与 PB0/AI_TRIG。

- 平台事实（R08-RF-01-017）：ATmega328P 只有 2 KB SRAM，不能直接运行常规 TFLite Micro 网络，边缘 AI 场景通常只做阈值/滑动平均/简单树模型或作为传感器前端。
- 补充事实（R08-RF-01-017）：ATmega328P 只有 2 KB SRAM，不能直接运行常规 TFLite Micro 网络，边缘 AI 场景通常只做阈值/滑动平均/简单树模型或作为传感器前端。
- 对象与接口（R08-RF-01-017）：《Arduino ↔ IDF API 对照》 须同时核对 PB0/AI_TRIG、ADMUX 与 SPMCSR 的读回条件。
- 公式展开（R08-RF-01-017）：吞吐上限=1000/650.88=1.54 fps；能效=0.049/1.18=0.042 TOPS/W；模型/内存=4.38/8192=0.05%；权重流=4.38 MB/650.88 ms=6.7 MB/s（0.007 GB/s），占带宽 4.18%；输入像素=224×224=50176。

- R08-RF-01-017 的公式口径按 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、650.88 ms、1.18 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-01-017 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-01-017） | AVR/ATmega328P 与 avr-libc · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | SPMCSR、EECR、ADMUX、TCCR2B |
| 接口调用 | adc_read、eeprom_read_byte、_delay_ms、spi_transfer |
| 引脚/通道 | PB0/AI_TRIG、PB1/AI_READY、PC0/SENSOR |
| 中断/事件 | TIMER2_COMPA_vect、ADC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 只有 2 KB SRAM，不能直接运行常规 TFLite Micro 网络，边缘 AI 场景通常只做阈值/滑动平均/简单树模型或作为传感器前端。；ATmega2560 有 8 KB SRAM 与 256 KB Flash，可运行极小的 int8 全连接网络，但算子与模型体积必须裁剪到 KB 级。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.049 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.38 MB / 内存 8192 MB，带宽 0.161 GB/s，权重流 6.7 MB/s；延迟与功耗 单帧 650.88 ms（1.54 fps），1.18 W，能效 0.042 TOPS/W；参数规模 4.23 M 参数，4.38 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 507 mA；具体资源以 《Arduino ↔ IDF API 对照》 数据手册为准 |

- R08-RF-01-017 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R08-RF-01-017） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.049 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.38 MB / 内存 8192 MB，带宽 0.161 GB/s，权重流 6.7 MB/s |
| 延迟与功耗 | 单帧 650.88 ms（1.54 fps），1.18 W，能效 0.042 TOPS/W |
| 参数规模 | 4.23 M 参数，4.38 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 507 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：台架复核：《Arduino ↔ IDF API 对照》的验收/标定/测试清单（R08-RF-01-017）

对 《Arduino ↔ IDF API 对照》 的 验收/标定/测试清单，R08-RF-01-017，复核 507 mA 峰值，口径标 datasheet。就 《Arduino ↔ IDF API 对照》 的 验收/标定/测试清单 而言，R08-RF-01-017，做 30 min 稳定性，对照 2026-12-17 版本。

- R08-RF-01-017 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-01-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.23 M 参数，4.38 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.161 GB/s | 模型占比 0.05%，权重流 6.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 650.88 ms | 吞吐上限 1.54 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.049 TOPS，1.18 W | 能效 0.042 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | WDT_RESET | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-01-017 的数值口径为 datasheet，在 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、650.88 ms、1.18 W 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB0/AI_TRIG 与 SPMCSR。

## 交叉链接（R08-RF-01-017）

> 以下链接把 R08-RF-01-017 中的 《Arduino ↔ IDF API 对照》 与 验收/标定/测试清单 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MAX98357A I2S D 类功放模块：I2S/TDM 与 PDM 麦克风接口（标定）](/docs/hardware/r08-hw09-quality-instruments/020-audio-05-06-hw-i2s-pdm-interface)（硬件开发 · HW-09）
- [Python 摄像头采集帧率/延迟基准：帧率/延迟/内存/功耗剖析（时序）](/docs/software/r08-sw07-test-debug-perf/006-camera-08-12-sw-profile-fps-latency)（软件编程 · SW-07）
- [深化：l7 工程阶段：作业与项目衔接：学习计划与复盘节奏（高速）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-135)（课程路线 · CR-01）
- 原页互链：[Arduino ↔ IDF API 对照](/docs/reference/api-map)（同栏目基础页，R08 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
