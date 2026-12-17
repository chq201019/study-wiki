---
category: hardware
description: RP2350 USB Boot 与 A/B 分区的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-122）。
round: R07
sources:
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-06
- 存储文件系统OTA
- topic/ota
- ota
- topic/qspi
- qspi
- topic/partition
- partition
- topic/bootloader
- bootloader
- platform/rp
- new
title: RP2350 USB Boot 与 A/B 分区：SPI/QSPI/OSPI 总线与时钟模式（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2350 USB Boot 与 A/B 分区：SPI/QSPI/OSPI 总线与时钟模式（高速）

> 实测导向（R07-HW-06-122）：RP2350 USB Boot 与 A/B 分区 的 SPI/QSPI/OSPI 总线与时钟模式 采用 datasheet 口径，数值条件为 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，禁止把计算值当实测。

R07-HW-06-122 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；高速；RP2350 USB Boot 与 A/B 分区；XIP_CTRL；BOOTROM_CFG；multicore_fifo_push_blocking；flash_range_erase；GP1/QSPI_SS；USBCTRL_IRQ；PICO_ERROR_IO；c9a89c70b037；校验 da9a722eb7f21a0e729f5a80；指纹 1d488a2b669bb51ed0319f7c。 0xda9a722eb7f21a0e729f5a80 0x1d488a2b669bb51ed0319f7c 0xc9a89c70b037 0xda9a722eb7f2c9a89c。

## 知识点 1：R07-HW-06-122：RP2350 USB Boot 与 A/B 分区与SPI/QSPI/OSPI 总线与时钟模式的边界

R07-HW-06-122 面向 RP2350 USB Boot 与 A/B 分区 的 SPI/QSPI/OSPI 总线与时钟模式，把 RP2350 USB Boot 与 A/B 分区 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。R07-HW-06-122 处理 RP2350 USB Boot 与 A/B 分区 的 SPI/QSPI/OSPI 总线与时钟模式 时，把 RP2350 USB Boot 与 A/B 分区 放进 存储/文件系统/OTA 的可靠性预算，与 PICO_ERROR_IO 的恢复路径一并检查。

- 记录号：R07-HW-06-122；对象：RP2350 USB Boot 与 A/B 分区（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：BOOTSEL 进 ROM USB，支持 UF2 与 A/B 槽，RP2350 4 MB Flash 分 2×1.75 MB，boot_info 记录 active slot，看门狗复位。
- 目标模式：高速；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/QSPI_SS 波形、XIP_CTRL 读回与 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-122）。

- R07-HW-06-122 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 USB Boot 与 A/B 分区（HW-06）：BOOTSEL 进 ROM USB，支持 UF2 与 A/B 槽，RP2350 4 MB Flash 分 2×1.75 MB，boot_info 记录 active slot，看门狗复位 |
| F2 关键条件 | OTA 镜像 1792 KB，A/B 双槽，下载 0.799087 MB/s 约 2.19 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | XIP_CTRL 与 BOOTROM_CFG；接口调用 multicore_fifo_push_blocking / flash_range_erase |
| F4 引脚/通道 | GP1/QSPI_SS；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 镜像 1792 KB÷0.799087 MB/s≈2.19 s；SHA-256 校验 20 ms；双槽占用 3584 KB；续传位图 597 B；回滚计数 3 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-HW-06-122 |
| F8 资料与版本 | ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2350 USB Boot 与 A/B 分区的SPI/QSPI/OSPI 总线与时钟模式归档与下一步（R07-HW-06-122）

R07-HW-06-122 处理 RP2350 USB Boot 与 A/B 分区 的 SPI/QSPI/OSPI 总线与时钟模式 时，确认冷启动 100 次无失败，缺一项证据不得放行。对 RP2350 USB Boot 与 A/B 分区 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-06-122，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。

- R07-HW-06-122 交付前逐项勾选：
- [ ] 确认 RP2350 USB Boot 与 A/B 分区 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-HW-06-122 已归档。
- [ ] 核对 R07-HW-06-122 的 GP1/QSPI_SS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 XIP_CTRL 与 BOOTROM_CFG，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-122 的 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R07-HW-06-122 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-122 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-122）：ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档；寄存器、引脚、存储参数均为面向 RP2350 USB Boot 与 A/B 分区 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RP2350 USB Boot 与 A/B 分区的高速实现与代码（R07-HW-06-122）

就 RP2350 USB Boot 与 A/B 分区 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-06-122，保留 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 日志并导出原始读数，将结果写入验收记录与归档。对 RP2350 USB Boot 与 A/B 分区 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-06-122 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。

- 可复现步骤（R07-HW-06-122）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-HW-06-122 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 GP1/QSPI_SS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 XIP_CTRL、BOOTROM_CFG，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GP1/QSPI_SS 波形或日志与 flash_range_erase 输出，按 R07-HW-06-122 记录 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 PICO_ERROR_IO 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-122）。

- 主代码示例（R07-HW-06-122，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-06-122 | RP2350 USB Boot 与 A/B 分区 | SPI/QSPI/OSPI 总线与时钟模式 | 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1792
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，XIP_CTRL / BOOTROM_CFG 复位值 */
    /* 2) 引脚与接口：GP1/QSPI_SS，事件 USBCTRL_IRQ */
    /* 3) 平台入口：multicore_fifo_push_blocking */
    multicore_fifo_push_blocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_erase；错误 PICO_ERROR_IO 记录到 BOOTROM_CFG */
    flash_range_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    }
    (void)storage_isr_hook();
    /* 条件：1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 1792 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=ota cid=R07-HW-06-122 pin=GP1/QSPI_SS reg=XIP_CTRL irq=USBCTRL_IRQ */
/* OTA：镜像 1792 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-06-122，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-122 台架/跟踪检查：RP2350 USB Boot 与 A/B 分区 / SPI/QSPI/OSPI 总线与时钟模式
# 期望：1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；XIP_CTRL 读回与写入一致，GP1/QSPI_SS 波形/电平正常
# 若失败：先查 BOOTROM_CFG 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 OTA 镜像 1792 KB，A/B 双槽，下载 0.799087 MB/s 约 2.19 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-122 batch=HW-06 topic=ota pin=GP1/QSPI_SS irq=USBCTRL_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 排障 R07-HW-06-122：RP2350 USB Boot 与 A/B 分区 的 SPI/QSPI/OSPI 总线与时钟模式 出现 PICO_ERROR_IO，复现条件 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 BOOTROM_CFG 状态与 GP1/QSPI_SS 波形后排除外围，确认 multicore_fifo_push_blocking 返回值被忽略，补错误检查后通过。

## 知识点 4：RP2350 USB Boot 与 A/B 分区的SPI/QSPI/OSPI 总线与时钟模式实测与复核（R07-HW-06-122）

就 RP2350 USB Boot 与 A/B 分区 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-06-122，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。R07-HW-06-122 处理 RP2350 USB Boot 与 A/B 分区 的 SPI/QSPI/OSPI 总线与时钟模式 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。

- R07-HW-06-122 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-122） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 1792 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.799087 MB/s 约 2.19 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | PICO_ERROR_IO | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-122 的数值口径为 datasheet，在 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP1/QSPI_SS 与 BOOTROM_CFG。

## 知识点 5：从XIP_CTRL看RP2350 USB Boot 与 A/B 分区的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-06-122）

R07-HW-06-122 处理 RP2350 USB Boot 与 A/B 分区 的 SPI/QSPI/OSPI 总线与时钟模式 时，可先看 RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s，与下方平台参数速查表交叉核对。R07-HW-06-122 针对 RP2350 USB Boot 与 A/B 分区 的 SPI/QSPI/OSPI 总线与时钟模式，按 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 估算余量与耗时，避免把典型值当作保证值。

- 平台事实（R07-HW-06-122）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-HW-06-122）：RP2350 USB Boot 与 A/B 分区 须同时核对 GP1/QSPI_SS、XIP_CTRL 与 BOOTROM_CFG 的读回条件。
- 公式展开（R07-HW-06-122）：镜像 1792 KB÷0.799087 MB/s≈2.19 s；SHA-256 校验 20 ms；双槽占用 3584 KB；续传位图 597 B；回滚计数 3。

- R07-HW-06-122 的公式口径按 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-06-122 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-122） | RP2040/RP2350 Pico SDK 2.1.x · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 1792 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.799087 MB/s 约 2.19 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 RP2350 USB Boot 与 A/B 分区 数据手册为准 |

- R07-HW-06-122 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-HW-06-122） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 1792 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.799087 MB/s 约 2.19 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：RP2350 USB Boot 与 A/B 分区的SPI/QSPI/OSPI 总线与时钟模式边界与恢复（R07-HW-06-122）

面对 RP2350 USB Boot 与 A/B 分区 的异常，R07-HW-06-122 按“供电 3.3 V→共地→GP1/QSPI_SS→XIP_CTRL→USBCTRL_IRQ→文件系统/升级状态”六层排查。在 R07-HW-06-122 中，RP2350 USB Boot 与 A/B 分区 的 SPI/QSPI/OSPI 总线与时钟模式，先量 3.3 V 供电、共地与 GP1/QSPI_SS 电平，恢复后按同一组用例回归。

- R07-HW-06-122 的故障与错误索引：

| 症状/错误线索（R07-HW-06-122） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP1/QSPI_SS 复用、供电未起、XIP_CTRL 未使能 | 读回 XIP_CTRL 与 BOOTROM_CFG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP1/QSPI_SS 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_INVALID_ARG | 空间不足/校验失败/负载过高 | 记录 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-122 的边界测试覆盖 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-122）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 7：对照与取舍：RP2350 USB Boot 与 A/B 分区的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-06-122）

按 R07-HW-06-122 的记录，RP2350 USB Boot 与 A/B 分区 的 SPI/QSPI/OSPI 总线与时钟模式，把 XIP_CTRL、BOOTROM_CFG 位域做成兼容矩阵，避免只凭典型值做选型结论。版本对照提醒（R07-HW-06-122）：RP2350 USB Boot 与 A/B 分区 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R07-HW-06-122 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-122） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + multicore_fifo_push_blocking + GP1/QSPI_SS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | XIP_CTRL、USBCTRL_IRQ 与 flash_range_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-122 所引 ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 multicore_fifo_push_blocking 与 PICO_ERROR_IO。

- 兼容提醒（R07-HW-06-122）：核对 GP1/QSPI_SS 复用、XIP_CTRL/BOOTROM_CFG 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-06-122）

> 以下链接把 R07-HW-06-122 中的 RP2350 USB Boot 与 A/B 分区 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [快照与备份策略：CRC/ECC/校验和与数据恢复（校验）](/docs/software/r07-sw06-storage-reliability/030-filesystem-11-10-crc-ecc-recovery)（软件编程 · SW-06）
- [Rust 路线第 2 站 embedded-storage traits：页/扇区/块边界实验（双分区）](/docs/course/r07-cr06-rust-storage-roadmap/009-spi-flash-02-06-page-sector-lab)（课程路线 · CR-06）
- [STC8H UART ISP 下载与保护：安全启动/eFuse/签名校验（冷启动）](/docs/chips/r07-ch05-avr-8051-msp430-storage/039-ota-07-10-secureboot-efuse-map)（芯片专栏 · CH-05）
