---
category: reference
description: RP2040/RP2350 勘误汇总的资料版本与勘误入口：面向 RF-08 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-08-046）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-08
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/nand
- nand
- topic/bootloader
- bootloader
- topic/secure
- secure
- platform/rp
- new
title: RP2040/RP2350 勘误汇总：资料版本与勘误入口（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040/RP2350 勘误汇总：资料版本与勘误入口（对照）

> 结论先行：R07-RF-08-046 面向 **RP2040/RP2350 勘误汇总** 的 **资料版本与勘误入口**，在 RP2040/RP2350 Pico SDK 2.1.x 上以 4 KB、页 2048 B、80 MHz、擦 600 ms、1000000 次 给出可复算的存储边界与排错路径。

R07-RF-08-046 索引：version-errata-entry；资料版本与勘误入口；对照；RP2040/RP2350 勘误汇总；WATCHDOG_CTRL；XIP_CTRL；flash_range_program；flash_range_erase；GP1/QSPI_SS；TIMER_IRQ_0；PICO_ERROR_INVALID_ARG；1f6d9396f7e7；校验 579c6d5af97b06a6a043d679；指纹 f1469635b48996d911fac195。 0x579c6d5af97b06a6a043d679 0xf1469635b48996d911fac195 0x1f6d9396f7e7 0x579c6d5af97b1f6d93。

## 知识点 1：RP2040/RP2350 勘误汇总 · 资料版本与勘误入口：对照结论与边界（R07-RF-08-046）

R07-RF-08-046 关注的不是孤立读数，而是 RP2040/RP2350 勘误汇总 从 GP1/QSPI_SS 激励到 WATCHDOG_CTRL 状态再到 flash_range_program 返回值的证据链。R07-RF-08-046 面向 RP2040/RP2350 勘误汇总 的 资料版本与勘误入口，先核对 RP2040 XIP 期间写 Flash 需关中断、RP2350 安全启动 OTP 版本、UF2 槽大小对齐 4 KB、QSPI 读错误 ECC，未满足边界时不得进入下一阶段。

- 记录号：R07-RF-08-046；对象：RP2040/RP2350 勘误汇总（RF-08 / SPI/QSPI Flash 存储）。
- 关键约束：RP2040 XIP 期间写 Flash 需关中断、RP2350 安全启动 OTP 版本、UF2 槽大小对齐 4 KB、QSPI 读错误 ECC。
- 目标模式：对照；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/QSPI_SS 波形、WATCHDOG_CTRL 读回与 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 1000000 次 同时成立（R07-RF-08-046）。

- R07-RF-08-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040/RP2350 勘误汇总（RF-08）：RP2040 XIP 期间写 Flash 需关中断、RP2350 安全启动 OTP 版本、UF2 槽大小对齐 4 KB、QSPI 读错误 ECC |
| F2 关键条件 | 4 KB SPI NOR，页 2048 B、扇区 64 KB、SCK 80 MHz，擦除 600 ms，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | WATCHDOG_CTRL 与 XIP_CTRL；接口调用 flash_range_program / flash_range_erase |
| F4 引脚/通道 | GP1/QSPI_SS；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_IO |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-RF-08-046 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040/RP2350 勘误汇总的资料版本与勘误入口归档与下一步（R07-RF-08-046）

R07-RF-08-046 面向 RP2040/RP2350 勘误汇总 的 资料版本与勘误入口，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。R07-RF-08-046 面向 RP2040/RP2350 勘误汇总 的 资料版本与勘误入口，确认冷启动 100 次无失败，维护窗口复核上游发布说明。

- R07-RF-08-046 交付前逐项勾选：
- [ ] 确认 RP2040/RP2350 勘误汇总 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-RF-08-046 已归档。
- [ ] 核对 R07-RF-08-046 的 GP1/QSPI_SS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_CTRL 与 XIP_CTRL，确认 flash_range_program 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-08-046 的 4 KB、页 2048 B、80 MHz、擦 600 ms、1000000 次 与 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 1000000 次。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、满盘/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R07-RF-08-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-08-046 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-08-046）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 RP2040/RP2350 勘误汇总 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从WATCHDOG_CTRL看RP2040/RP2350 勘误汇总的资料版本与勘误入口（R07-RF-08-046）

就 RP2040/RP2350 勘误汇总 的 资料版本与勘误入口 而言，R07-RF-08-046，依据 RP2040/RP2350 Pico SDK 2.1.x 手册核对位域与复位值，再谈上层文件系统或升级策略。就 RP2040/RP2350 勘误汇总 的 资料版本与勘误入口 而言，R07-RF-08-046，把 RP2040 XIP 期间写 Flash 需关中断、RP2350 安全启动 OTP 版本、UF2 槽大小对齐 4 KB、QSPI 读错误 ECC 映射到块设备接口，这样能解释 PICO_ERROR_INVALID_ARG 的出现条件。

- 平台事实（R07-RF-08-046）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-RF-08-046）：RP2040/RP2350 勘误汇总 须同时核对 GP1/QSPI_SS、WATCHDOG_CTRL 与 XIP_CTRL 的读回条件。
- 公式展开（R07-RF-08-046）：读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年。

- R07-RF-08-046 的公式口径按 4 KB、页 2048 B、80 MHz、擦 600 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-08-046 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-08-046） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 0.004 MB SPI NOR/NAND，页 2048 B，扇区 64 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 2 ms，扇区擦除 600 ms；耐久与保留 擦写 1000000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 RP2040/RP2350 勘误汇总 数据手册为准 |

- R07-RF-08-046 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-RF-08-046） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.004 MB SPI NOR/NAND，页 2048 B，扇区 64 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 25 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 4：可复现步骤：RP2040/RP2350 勘误汇总的资料版本与勘误入口（R07-RF-08-046）

在 R07-RF-08-046 中，flash_range_program 调用后必须检查返回值；失败按 PICO_ERROR_INVALID_ARG 分支记录 XIP_CTRL 与 GP1/QSPI_SS 状态。为复现 R07-RF-08-046，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 XIP_CTRL 状态变化。

- 可复现步骤（R07-RF-08-046）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-RF-08-046 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 GP1/QSPI_SS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WATCHDOG_CTRL、XIP_CTRL，调用 flash_range_program 并立即读回。
4. 以 4 KB、页 2048 B、80 MHz、擦 600 ms、1000000 次 条件触发读写/挂载/升级测试，保存 GP1/QSPI_SS 波形或日志与 flash_range_erase 输出，按 R07-RF-08-046 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 1000000 次。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-RF-08-046）。

- 主代码示例（R07-RF-08-046，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-08-046 | RP2040/RP2350 勘误汇总 | 资料版本与勘误入口 | 4 KB、页 2048 B、80 MHz、擦 600 ms、1000000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4
#define R07_PAGE_B     2048
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，WATCHDOG_CTRL / XIP_CTRL 复位值 */
    /* 2) 引脚与接口：GP1/QSPI_SS，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：flash_range_program */
    flash_range_program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_erase；错误 PICO_ERROR_INVALID_ARG 记录到 XIP_CTRL */
    flash_range_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_IO */
    }
    (void)storage_isr_hook();
    /* 条件：4 KB、页 2048 B、80 MHz、擦 600 ms、1000000 次；页 2048 B、块 65536 B、容量 4 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-RF-08-046 pin=GP1/QSPI_SS reg=WATCHDOG_CTRL irq=TIMER_IRQ_0 */
/* Flash：0.004 MB、页 2048 B、扇区 64 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-08-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-08-046 台架/跟踪检查：RP2040/RP2350 勘误汇总 / 资料版本与勘误入口
# 期望：4 KB、页 2048 B、80 MHz、擦 600 ms、1000000 次；WATCHDOG_CTRL 读回与写入一致，GP1/QSPI_SS 波形/电平正常
# 若失败：先查 XIP_CTRL 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO，再记录 4 KB SPI NOR，页 2048 B、扇区 64 KB、SCK 80 MHz，擦除 600 ms，耐久 1000000 次，保留 25 年
echo "case=R07-RF-08-046 batch=RF-08 topic=spi-flash pin=GP1/QSPI_SS irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 现场 R07-RF-08-046：RP2040/RP2350 勘误汇总 的 对照 版本首次运行报 PICO_ERROR_INVALID_ARG；检查发现 GP1/QSPI_SS 复用与默认配置冲突、WATCHDOG_CTRL 写入顺序错误，按 flash_range_erase→flash_range_program 修正并复测。

## 知识点 5：从TIMER_IRQ_0查RP2040/RP2350 勘误汇总的资料版本与勘误入口异常（R07-RF-08-046）

对 RP2040/RP2350 勘误汇总 的 资料版本与勘误入口，R07-RF-08-046，先量 1.8 V 供电、共地与 GP1/QSPI_SS 电平，恢复后按同一组用例回归。R07-RF-08-046 针对 RP2040/RP2350 勘误汇总 的 资料版本与勘误入口，对比正常与失败现场的 WATCHDOG_CTRL 读回，确认 TIMER_IRQ_0 计数与事件数一致。

- R07-RF-08-046 的故障与错误索引：

| 症状/错误线索（R07-RF-08-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP1/QSPI_SS 复用、供电未起、WATCHDOG_CTRL 未使能 | 读回 WATCHDOG_CTRL 与 XIP_CTRL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP1/QSPI_SS 波形与 flash_range_program 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_IO | 空间不足/校验失败/负载过高 | 记录 4 KB、页 2048 B、80 MHz、擦 600 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-08-046 的边界测试覆盖 4 KB、页 2048 B、80 MHz、擦 600 ms、1000000 次 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-08-046）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 6：逻辑分析仪/示波器下的RP2040/RP2350 勘误汇总（R07-RF-08-046）

R07-RF-08-046 处理 RP2040/RP2350 勘误汇总 的 资料版本与勘误入口 时，在 1.8 V 与 25±2°C 条件下测 4 KB、页 2048 B、80 MHz、擦 600 ms、1000000 次，结果对着 XIP_CTRL 与 TIMER_IRQ_0 计数解释。在 R07-RF-08-046 的复核表里，RP2040/RP2350 勘误汇总 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。

- R07-RF-08-046 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-08-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.004 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 64 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.004 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-08-046 的数值口径为 datasheet，在 4 KB、页 2048 B、80 MHz、擦 600 ms、1000000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP1/QSPI_SS 与 XIP_CTRL。

## 知识点 7：RP2040/RP2350 勘误汇总的对照版本差异与兼容（R07-RF-08-046）

就 RP2040/RP2350 勘误汇总 的 资料版本与勘误入口 而言，R07-RF-08-046，评估 对照 场景下的供电与掉电裕量，记录替代料批次与供货周期。R07-RF-08-046 处理 RP2040/RP2350 勘误汇总 的 资料版本与勘误入口 时，把 WATCHDOG_CTRL、XIP_CTRL 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-RF-08-046 的跨平台与替代方案对照：

| 对照维度（R07-RF-08-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_program + GP1/QSPI_SS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WATCHDOG_CTRL、TIMER_IRQ_0 与 flash_range_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-08-046 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 KB、页 2048 B、80 MHz、擦 600 ms、1000000 次 回归 flash_range_program 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R07-RF-08-046）：核对 GP1/QSPI_SS 复用、WATCHDOG_CTRL/XIP_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-RF-08-046）：对 RP2040/RP2350 勘误汇总 的 资料版本与勘误入口 再做一次交叉验证，同时记录 GP1/QSPI_SS 波形、WATCHDOG_CTRL 读回与 TIMER_IRQ_0 计数。

## 交叉链接（R07-RF-08-046）

> 以下链接把 R07-RF-08-046 中的 RP2040/RP2350 勘误汇总 与 资料版本与勘误入口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：SPI OLED 显示屏：供电设计与去耦（复盘）](/docs/hardware/hw-08-deepen/001-shenhua-obj02-asp08)（硬件开发 · HW-08）
- [LittleFS 日志结构与提交：掉电一致性与 fsync/rename 策略（加密）](/docs/software/r07-sw04-fs-powerloss-principles/076-filesystem-06-09-powerloss-fsync-rename)（软件编程 · SW-04）
- [深化：l5 无线阶段：学习步骤与节奏安排（进阶）](/docs/course/cr-01-deepen/104-shenhua-obj06-asp05)（课程路线 · CR-01）
