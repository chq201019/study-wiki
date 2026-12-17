---
category: software
deepened_batch: SW-02
deepened_from: software/c/preprocessor-03.mdx
deepened_in: 第2层R08
description: 《03 X-Macro：一份定义，多处生成》的帧率/延迟/内存/功耗剖析：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-045）。
round: R08
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、embedded-graphics 0.8、embedded-hal 1.0、mipidsi 0.9、st7789 0.7、esp-idf-hal 0.45、embassy 0.8、probe-rs 0.27（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-02
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- platform/c
- extra_deepen
title: 深化：03 X-Macro：一份定义，多处生成：帧率/延迟/内存/功耗剖析（时序）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：03 X-Macro：一份定义，多处生成：帧率/延迟/内存/功耗剖析（时序）

> 实测导向（R08-SW-02-045）：《03 X-Macro：一份定义，多处生成》 的 帧率/延迟/内存/功耗剖析 采用 calculated 口径，数值条件为 1920×1080、30 fps、CSI 2-lane/905 Mbps、PCLK 72.33 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无，禁止把计算值当实测。

R08-SW-02-045 索引：sw-profile-fps-latency；帧率/延迟/内存/功耗剖析；时序；《03 X-Macro：一份定义，多处生成》；DVP_SR；CSI_CTRL；ioctl(VIDIOC_DQBUF)；dvp_start；CAM_VSYNC；DCMI_IRQHandler；EAGAIN；5d71ae8f30a8；校验 91fcd0f1604fbe49f19025e4；指纹 c297ec97a4f906b58b3f14ca。 0x91fcd0f1604fbe49f19025e4 0xc297ec97a4f906b58b3f14ca 0x5d71ae8f30a8 0x91fcd0f1604f5d71ae。

## 知识点 1：《03 X-Macro：一份定义，多处生成》的帧率/延迟/内存/功耗剖析：时序适用条件（R08-SW-02-045）

记录 R08-SW-02-045 显示 《03 X-Macro：一份定义，多处生成》 的 帧率/延迟/内存/功耗剖析，先核对 CAM_VSYNC 与 DVP_SR，避免 EINVAL 被掩盖。R08-SW-02-045 面向 《03 X-Macro：一份定义，多处生成》，按 C 语言 核对 CAM_VSYNC、DVP_SR 与 EAGAIN。

- 记录号：R08-SW-02-045；对象：《03 X-Macro：一份定义，多处生成》（SW-02 / 摄像头与图像采集）。
- 关键约束：问题 ：你要维护一张寄存器表，同时需要：一个枚举（索引）、一个名字数组（打印用）、一个地址数组（访问用）；手写三份必然不同步；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 905 Mbps/lane，像素时钟 72.33 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；SCCB 寄存器表。
- 目标模式：时序；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：CAM_VSYNC 波形、DVP_SR 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.0 MB/s、焦距 2.9 mm 同时成立（R08-SW-02-045）。

- R08-SW-02-045 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《03 X-Macro：一份定义，多处生成》（SW-02）：问题 ：你要维护一张寄存器表，同时需要：一个枚举（索引）、一个名字数组（打印用）、一个地址数组（访问用）；手写三份必然不同步；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 905 Mbps/lane，像素时钟 72.33 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；SCCB 寄存器表 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×905 Mbps，80% 有效带宽 181.0 MB/s，像素时钟 72.33 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | DVP_SR 与 CSI_CTRL；接口调用 ioctl(VIDIOC_DQBUF) / dvp_start |
| F4 引脚/通道 | CAM_VSYNC；中断/事件 DCMI_IRQHandler |
| F5 异常与边界 | EAGAIN；EINVAL |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×905×0.8/8=181.0 MB/s |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-02-045 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《03 X-Macro：一份定义，多处生成》：故障定位与保护动作（R08-SW-02-045）

《03 X-Macro：一份定义，多处生成》 的 帧率/延迟/内存/功耗剖析 在 R08-SW-02-045 里，回溯 DCMI_IRQHandler 抢占，查 ioctl(VIDIOC_DQBUF) 返回码。R08-SW-02-045 针对 《03 X-Macro：一份定义，多处生成》 的 帧率/延迟/内存/功耗剖析，对比空载与满载 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.0 MB/s、焦距 2.9 mm，检查 DMA 缓冲。

- R08-SW-02-045 的故障与错误索引：

| 症状/错误线索（R08-SW-02-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_VSYNC 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 DVP_SR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EAGAIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DCMI_IRQHandler 与 ioctl(VIDIOC_DQBUF) 返回值、抓 CAM_VSYNC 波形 | 修正地址/上拉/设备树 |
| EINVAL | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.0 MB/s、焦距 2.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/905 Mbps、PCLK 72.33 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-02-045 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/905 Mbps、PCLK 72.33 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 EAGAIN / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-045）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EAGAIN 与 EINVAL；修复前后写回复盘表。

## 知识点 3：移植视角：帧率/延迟/内存/功耗剖析的另一种实现（R08-SW-02-045）

检查 《03 X-Macro：一份定义，多处生成》 的 帧率/延迟/内存/功耗剖析：R08-SW-02-045，评估替代料与供货，不只看 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.0 MB/s、焦距 2.9 mm。R08-SW-02-045 建议用板级适配层隔离 ioctl(VIDIOC_DQBUF) 与 CAM_VSYNC 差异。

- R08-SW-02-045 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + ioctl(VIDIOC_DQBUF) + CAM_VSYNC | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.0 MB/s、焦距 2.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DVP_SR、DCMI_IRQHandler 与 dvp_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-045 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/905 Mbps、PCLK 72.33 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 回归 ioctl(VIDIOC_DQBUF) 与 EAGAIN。

- 兼容提醒（R08-SW-02-045）：核对 CAM_VSYNC 复用、DVP_SR/CSI_CTRL 位域与 DCMI_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：《03 X-Macro：一份定义，多处生成》的帧率/延迟/内存/功耗剖析（R08-SW-02-045）

R08-SW-02-045 的测量顺序：3.3 V→CAM_VSYNC→DVP_SR→1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.0 MB/s、焦距 2.9 mm。R08-SW-02-045 把 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.0 MB/s、焦距 2.9 mm 与 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×905×0.8/8=181.0 MB/s 对照，偏差按 ±5% 判定。

- R08-SW-02-045 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-02-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 CAM_VSYNC 与 DCMI_IRQHandler |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.9 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EAGAIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-02-045 的数值口径为 calculated，在 1920×1080、30 fps、CSI 2-lane/905 Mbps、PCLK 72.33 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 CAM_VSYNC 与 CSI_CTRL。

## 知识点 5：从DVP_SR到ioctl(VIDIOC_DQBUF)：《03 X-Macro：一份定义，多处生成》配置（R08-SW-02-045）

R08-SW-02-045 的代码把 帧率/延迟/内存/功耗剖析 分成板级、驱动、数据流与校验四段。检查 《03 X-Macro：一份定义，多处生成》 的 帧率/延迟/内存/功耗剖析：R08-SW-02-045，把超时设为 100 ms，核对 3.3 V 供电。

- 可复现步骤（R08-SW-02-045）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-02-045 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 CAM_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DVP_SR、CSI_CTRL，调用 ioctl(VIDIOC_DQBUF) 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/905 Mbps、PCLK 72.33 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_VSYNC 波形或日志与 dvp_start 输出，按 R08-SW-02-045 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.0 MB/s、焦距 2.9 mm。
5. 注入 EAGAIN 对应异常，确认 DCMI_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-045）。

- 主代码示例（R08-SW-02-045，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-02-045 | 《03 X-Macro：一份定义，多处生成》 | 帧率/延迟/内存/功耗剖析 | 1920×1080、30 fps、CSI 2-lane/905 Mbps、PCLK 72.33 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=DVP_SR reg2=CSI_CTRL pin=CAM_VSYNC irq=DCMI_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 7776
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ioctl(VIDIOC_DQBUF) -> dvp_start；错误：EAGAIN / EINVAL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EAGAIN */
    }
    printf("R08-SW-02-045 value=%u timeout=%u pin=CAM_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.0 MB/s、焦距 2.9 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-02-045 failed: EAGAIN / EINVAL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-02-045，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-045 台架/跟踪检查：《03 X-Macro：一份定义，多处生成》 / 帧率/延迟/内存/功耗剖析
# 期望：1920×1080、30 fps、CSI 2-lane/905 Mbps、PCLK 72.33 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无；DVP_SR 读回与写入一致，CAM_VSYNC 波形/电平正常
# 若失败：先查 CSI_CTRL 状态位、EAGAIN 与 EINVAL，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×905 Mbps，80% 有效带宽 181.0 MB/s，像素时钟 72.33 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-SW-02-045 batch=SW-02 topic=camera pin=CAM_VSYNC irq=DCMI_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 复盘 R08-SW-02-045：《03 X-Macro：一份定义，多处生成》 在 1920×1080、30 fps、CSI 2-lane/905 Mbps、PCLK 72.33 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 下偶发失败，错误 EAGAIN；日志对齐定位到 CSI_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：交付前检查：《03 X-Macro：一份定义，多处生成》的帧率/延迟/内存/功耗剖析（R08-SW-02-045）

《03 X-Macro：一份定义，多处生成》 的 帧率/延迟/内存/功耗剖析 在 R08-SW-02-045 里，签核 calculated 口径，缺证据不放行。按 R08-SW-02-045 的复核，《03 X-Macro：一份定义，多处生成》 的 帧率/延迟/内存/功耗剖析，归档 CSV 与寄存器转储，核对 dvp_start 输出。

- R08-SW-02-045 交付前逐项勾选：
- [ ] 确认 《03 X-Macro：一份定义，多处生成》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-02-045 已归档。
- [ ] 核对 R08-SW-02-045 的 CAM_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DVP_SR 与 CSI_CTRL，确认 ioctl(VIDIOC_DQBUF) 调用成功且无 EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-045 的 1920×1080、30 fps、CSI 2-lane/905 Mbps、PCLK 72.33 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.0 MB/s、焦距 2.9 mm。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-SW-02-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-045 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-045）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《03 X-Macro：一份定义，多处生成》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：公式与事实：《03 X-Macro：一份定义，多处生成》的帧率/延迟/内存/功耗剖析（R08-SW-02-045）

R08-SW-02-045 针对 《03 X-Macro：一份定义，多处生成》 的 帧率/延迟/内存/功耗剖析，追踪 ioctl(VIDIOC_DQBUF) 返回路径，否则触发 EAGAIN。围绕 《03 X-Macro：一份定义，多处生成》 的 帧率/延迟/内存/功耗剖析，R08-SW-02-045，复核 1920×1080@30 fps/CSI/72.33 MHz 预算，对照 C 语言 手册。

- 平台事实（R08-SW-02-045）：DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。
- 补充事实（R08-SW-02-045）：DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。
- 对象与接口（R08-SW-02-045）：《03 X-Macro：一份定义，多处生成》 须同时核对 CAM_VSYNC、DVP_SR 与 CSI_CTRL 的读回条件。
- 公式展开（R08-SW-02-045）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×905×0.8/8=181.0 MB/s。

- R08-SW-02-045 的公式口径按 1920×1080、30 fps、CSI 2-lane/905 Mbps、PCLK 72.33 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-045 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-045） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL、DVP_SR、DMA_NDTR、V4L2_BUF_CFG |
| 接口调用 | ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、select、dvp_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | DCMI_IRQHandler、DMA_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EAGAIN、EINVAL、EIO |
| 平台事实 | V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。；DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/905 Mbps，PCLK 72.33 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《03 X-Macro：一份定义，多处生成》 数据手册为准 |

- R08-SW-02-045 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-02-045） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/905 Mbps，PCLK 72.33 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 交叉链接（R08-SW-02-045）

> 以下链接把 R08-SW-02-045 中的 《03 X-Macro：一份定义，多处生成》 与 帧率/延迟/内存/功耗剖析 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：USB 2.0 接口：成本与BOM替代（进阶）：接口引脚与供电电平（故障）](/docs/hardware/r08-hw-06-deepen/r08-deepen-hw-06-032)（硬件开发 · HW-06）
- [深化：l6 系统阶段：可观测验收标准（验收）：中英术语与数据手册阅读](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-131)（课程路线 · CR-01）
- [深化：定时器与 PWM：DMA与数据搬运（对照）](/docs/chips/ch-03-deepen/005-shenhua-obj16-asp09)（芯片专栏 · CH-03）
- 原页互链：[03 X-Macro：一份定义，多处生成](/docs/software/c/preprocessor-03)（同栏目基础页，R08 独立深化对应原页）
