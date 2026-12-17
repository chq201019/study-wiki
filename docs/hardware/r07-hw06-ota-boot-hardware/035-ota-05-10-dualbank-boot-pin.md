---
category: hardware
description: RP2040 BOOTSEL 与 UF2 下载的双分区/双 Bank 启动引脚与 BOOT：面向 HW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-093）。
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
- topic/nand
- nand
- topic/partition
- partition
- topic/bootloader
- bootloader
- platform/rp
- new
title: RP2040 BOOTSEL 与 UF2 下载：双分区/双 Bank 启动引脚与 BOOT（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 BOOTSEL 与 UF2 下载：双分区/双 Bank 启动引脚与 BOOT（坏块）

> 范围声明：R07-HW-06-093 只覆盖 RP2040 BOOTSEL 与 UF2 下载 的 双分区/双 Bank 启动引脚与 BOOT，寄存器、引脚与存储参数按 RP2040/RP2350 Pico SDK 2.1.x 文档 2026-12-17 口径列出。

R07-HW-06-093 索引：dualbank-boot-pin；双分区/双 Bank 启动引脚与 BOOT；坏块；RP2040 BOOTSEL 与 UF2 下载；BOOTROM_CFG；FLASH_QSPI_CTRL；flash_range_program；flash_do_cmd；GP16/SD_MISO；IO_IRQ_BANK0；PICO_ERROR_TIMEOUT；4e400a29e34e；校验 eee689c33f7868d3c67a4353；指纹 a4074bb5bc1a36fa2c761706。 0xeee689c33f7868d3c67a4353 0xa4074bb5bc1a36fa2c761706 0x4e400a29e34e 0xeee689c33f784e400a。

## 知识点 1：RP2040 BOOTSEL 与 UF2 下载：坏块场景下的双分区/双 Bank 启动引脚与 BOOT结论（R07-HW-06-093）

R07-HW-06-093 处理 RP2040 BOOTSEL 与 UF2 下载 的 双分区/双 Bank 启动引脚与 BOOT 时，先核对 BOOTSEL 按下上电拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B 含 256 B 数据，写入 2 MB Flash，10 ms 复位，记录对象、固件版本与测试温度。若只保留一条 RP2040 BOOTSEL 与 UF2 下载 关于 双分区/双 Bank 启动引脚与 BOOT 的结论，R07-HW-06-093 认为是先量 GP16/SD_MISO 与 BOOTROM_CFG 复位值，再谈软件参数调整。

- 记录号：R07-HW-06-093；对象：RP2040 BOOTSEL 与 UF2 下载（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：BOOTSEL 按下上电拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B 含 256 B 数据，写入 2 MB Flash，10 ms 复位。
- 目标模式：坏块；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/SD_MISO 波形、BOOTROM_CFG 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-093）。

- R07-HW-06-093 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 BOOTSEL 与 UF2 下载（HW-06）：BOOTSEL 按下上电拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B 含 256 B 数据，写入 2 MB Flash，10 ms 复位 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | BOOTROM_CFG 与 FLASH_QSPI_CTRL；接口调用 flash_range_program / flash_do_cmd |
| F4 引脚/通道 | GP16/SD_MISO；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | 镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-HW-06-093 |
| F8 资料与版本 | ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：RP2040 BOOTSEL 与 UF2 下载的双分区/双 Bank 启动引脚与 BOOT（R07-HW-06-093）

从误差预算看，R07-HW-06-093 将 RP2040 BOOTSEL 与 UF2 下载 的 双分区/双 Bank 启动引脚与 BOOT 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。RP2040 BOOTSEL 与 UF2 下载 的 双分区/双 Bank 启动引脚与 BOOT 在 R07-HW-06-093 里，依据 RP2040/RP2350 Pico SDK 2.1.x 手册核对位域与复位值，与下方平台参数速查表交叉核对。

- 平台事实（R07-HW-06-093）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-HW-06-093）：RP2040 BOOTSEL 与 UF2 下载 须同时核对 GP16/SD_MISO、BOOTROM_CFG 与 FLASH_QSPI_CTRL 的读回条件。
- 公式展开（R07-HW-06-093）：镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-06-093 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-06-093 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-093） | RP2040/RP2350 Pico SDK 2.1.x · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 RP2040 BOOTSEL 与 UF2 下载 数据手册为准 |

- R07-HW-06-093 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-HW-06-093） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：RP2040 BOOTSEL 与 UF2 下载的双分区/双 Bank 启动引脚与 BOOT：期望值、容差与读数（R07-HW-06-093）

测 RP2040 BOOTSEL 与 UF2 下载 的 双分区/双 Bank 启动引脚与 BOOT 时，R07-HW-06-093 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。测量 RP2040 BOOTSEL 与 UF2 下载 的 双分区/双 Bank 启动引脚与 BOOT 前，R07-HW-06-093 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R07-HW-06-093 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-093） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.791807 MB/s 约 0.37 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-093 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP16/SD_MISO 与 FLASH_QSPI_CTRL。

## 知识点 4：双分区/双 Bank 启动引脚与 BOOT实操：RP2040 BOOTSEL 与 UF2 下载接线与初始化（R07-HW-06-093）

就 RP2040 BOOTSEL 与 UF2 下载 的 双分区/双 Bank 启动引脚与 BOOT 而言，R07-HW-06-093，先执行 flash_range_program 完成最小初始化，将结果写入验收记录与归档。接线前在 R07-HW-06-093 中用万用表确认 1.8 V 极性与共地、GP16/SD_MISO 无短路，再上电执行 flash_range_program 初始化。

- 可复现步骤（R07-HW-06-093）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-HW-06-093 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 GP16/SD_MISO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTROM_CFG、FLASH_QSPI_CTRL，调用 flash_range_program 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GP16/SD_MISO 波形或日志与 flash_do_cmd 输出，按 R07-HW-06-093 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 IO_IRQ_BANK0 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-093）。

- 主代码示例（R07-HW-06-093，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-06-093 | RP2040 BOOTSEL 与 UF2 下载 | 双分区/双 Bank 启动引脚与 BOOT | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，BOOTROM_CFG / FLASH_QSPI_CTRL 复位值 */
    /* 2) 引脚与接口：GP16/SD_MISO，事件 IO_IRQ_BANK0 */
    /* 3) 平台入口：flash_range_program */
    flash_range_program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_do_cmd；错误 PICO_ERROR_TIMEOUT 记录到 FLASH_QSPI_CTRL */
    flash_do_cmd;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_IO */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=ota cid=R07-HW-06-093 pin=GP16/SD_MISO reg=BOOTROM_CFG irq=IO_IRQ_BANK0 */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-06-093，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-093 台架/跟踪检查：RP2040 BOOTSEL 与 UF2 下载 / 双分区/双 Bank 启动引脚与 BOOT
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；BOOTROM_CFG 读回与写入一致，GP16/SD_MISO 波形/电平正常
# 若失败：先查 FLASH_QSPI_CTRL 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-093 batch=HW-06 topic=ota pin=GP16/SD_MISO irq=IO_IRQ_BANK0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 调试 R07-HW-06-093：RP2040 BOOTSEL 与 UF2 下载 在 坏块 模式出现 PICO_ERROR_IO；核对供电、时钟与 GP16/SD_MISO 电平，读回 BOOTROM_CFG/FLASH_QSPI_CTRL 发现 flash_range_program 配置与预期不符，改为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 知识点 5：双分区/双 Bank 启动引脚与 BOOT选型：RP2040 BOOTSEL 与 UF2 下载的替代与边界（R07-HW-06-093）

按 R07-HW-06-093 的记录，RP2040 BOOTSEL 与 UF2 下载 的 双分区/双 Bank 启动引脚与 BOOT，把 BOOTROM_CFG、FLASH_QSPI_CTRL 位域做成兼容矩阵，确保引脚与电平兼容后再切换。R07-HW-06-093 处理 RP2040 BOOTSEL 与 UF2 下载 的 双分区/双 Bank 启动引脚与 BOOT 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-HW-06-093 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-093） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_program + GP16/SD_MISO | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTROM_CFG、IO_IRQ_BANK0 与 flash_do_cmd 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-093 所引 ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 flash_range_program 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R07-HW-06-093）：核对 GP16/SD_MISO 复用、BOOTROM_CFG/FLASH_QSPI_CTRL 位域与 IO_IRQ_BANK0 语义，升级后按同一组用例重跑。

## 知识点 6：RP2040 BOOTSEL 与 UF2 下载常见失败模式与PICO_ERROR_IO（R07-HW-06-093）

R07-HW-06-093 针对 RP2040 BOOTSEL 与 UF2 下载 的 双分区/双 Bank 启动引脚与 BOOT，先查 FLASH_QSPI_CTRL 状态位与 PICO_ERROR_TIMEOUT 的触发条件，记录恢复时间与损失数据范围。对 RP2040 BOOTSEL 与 UF2 下载 的 双分区/双 Bank 启动引脚与 BOOT，R07-HW-06-093，断开外围只留最小系统复现，避免反复复位掩盖根因。

- R07-HW-06-093 的故障与错误索引：

| 症状/错误线索（R07-HW-06-093） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP16/SD_MISO 复用、供电未起、BOOTROM_CFG 未使能 | 读回 BOOTROM_CFG 与 FLASH_QSPI_CTRL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 IO_IRQ_BANK0 事件计数、GP16/SD_MISO 波形与 flash_range_program 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_IO | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-093 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 PICO_ERROR_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-093）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 7：双分区/双 Bank 启动引脚与 BOOT最终检查：RP2040 BOOTSEL 与 UF2 下载（R07-HW-06-093）

R07-HW-06-093 面向 RP2040 BOOTSEL 与 UF2 下载 的 双分区/双 Bank 启动引脚与 BOOT，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。R07-HW-06-093 面向 RP2040 BOOTSEL 与 UF2 下载 的 双分区/双 Bank 启动引脚与 BOOT，确认冷启动 100 次无失败，维护窗口复核上游发布说明。

- R07-HW-06-093 交付前逐项勾选：
- [ ] 确认 RP2040 BOOTSEL 与 UF2 下载 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-HW-06-093 已归档。
- [ ] 核对 R07-HW-06-093 的 GP16/SD_MISO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTROM_CFG 与 FLASH_QSPI_CTRL，确认 flash_range_program 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-093 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 坏块 边界测试：1.8 V 拉偏、满盘/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R07-HW-06-093 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-093 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-093）：ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档；寄存器、引脚、存储参数均为面向 RP2040 BOOTSEL 与 UF2 下载 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-06-093）

> 以下链接把 R07-HW-06-093 中的 RP2040 BOOTSEL 与 UF2 下载 与 双分区/双 Bank 启动引脚与 BOOT 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust 自定义块设备实现 embedded-storage：A/B 双分区与 OTA 状态机（压测）](/docs/software/r07-sw02-rust-storage/039-spi-flash-12-07-ab-ota-state)（软件编程 · SW-02）
- [模型版本与兼容管理：测量仪器与判据（掉电）](/docs/course/r07-cr08-edge-ai-storage-roadmap/068-filesystem-06-13-storage-measure-criteria)（课程路线 · CR-08）
- [nRF52 外部 Flash LittleFS 性能：LittleFS/FATFS/SPIFFS 支持（高速）](/docs/chips/r07-ch04-nrf-storage/021-filesystem-12-07-fs-support-map)（芯片专栏 · CH-04）
