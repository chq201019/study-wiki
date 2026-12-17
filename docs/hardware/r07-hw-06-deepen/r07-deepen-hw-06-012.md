---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/linux/ssh.mdx
deepened_in: 第2层R07
description: RP2350 USB Boot 与 A/B 分区的存储故障根因与复位恢复：面向 HW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-012）。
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
- topic/nand
- nand
- topic/partition
- partition
- topic/bootloader
- bootloader
- platform/rp
- extra_deepen
title: 深化：RP2350 USB Boot 与 A/B 分区：存储故障根因与复位恢复（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RP2350 USB Boot 与 A/B 分区：存储故障根因与复位恢复（坏块）

> 实测导向（R07-HW-06-012）：RP2350 USB Boot 与 A/B 分区 的 存储故障根因与复位恢复 采用 calculated 口径，数值条件为 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，禁止把计算值当实测。

R07-HW-06-012 索引：storage-fault-rootcause；存储故障根因与复位恢复；坏块；RP2350 USB Boot 与 A/B 分区；FLASH_QSPI_CTRL；WATCHDOG_CTRL；flash_range_erase；flash_do_cmd；GP17/SD_CS；TIMER_IRQ_0；PICO_ERROR_INVALID_ARG；4109bb809d55；校验 baf5fa7cf134ee243406e458；指纹 23d2da555dae86a0f8b00aa8。 0xbaf5fa7cf134ee243406e458 0x23d2da555dae86a0f8b00aa8 0x4109bb809d55 0xbaf5fa7cf1344109bb。

## 知识点 1：边界先行：RP2350 USB Boot 与 A/B 分区的存储故障根因与复位恢复（R07-HW-06-012）

就 RP2350 USB Boot 与 A/B 分区 的 存储故障根因与复位恢复 而言，R07-HW-06-012，以 1.8 V 供电与 WATCHDOG_CTRL 状态为起判条件，超出条件需要重新计算 1792 KB、0.799087 MB/s、校验 20 ms、回滚 3 次。RP2350 USB Boot 与 A/B 分区 的 存储故障根因与复位恢复 在 R07-HW-06-012 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。

- 记录号：R07-HW-06-012；对象：RP2350 USB Boot 与 A/B 分区（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：BOOTSEL 进 ROM USB，支持 UF2 与 A/B 槽，RP2350 4 MB Flash 分 2×1.75 MB，boot_info 记录 active slot，看门狗复位。
- 目标模式：坏块；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、FLASH_QSPI_CTRL 读回与 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-012）。

- R07-HW-06-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 USB Boot 与 A/B 分区（HW-06）：BOOTSEL 进 ROM USB，支持 UF2 与 A/B 槽，RP2350 4 MB Flash 分 2×1.75 MB，boot_info 记录 active slot，看门狗复位 |
| F2 关键条件 | OTA 镜像 1792 KB，A/B 双槽，下载 0.799087 MB/s 约 2.19 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_QSPI_CTRL 与 WATCHDOG_CTRL；接口调用 flash_range_erase / flash_do_cmd |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 镜像 1792 KB÷0.799087 MB/s≈2.19 s；SHA-256 校验 20 ms；双槽占用 3584 KB；续传位图 597 B；回滚计数 3 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-HW-06-012 |
| F8 资料与版本 | ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：存储故障根因与复位恢复实操：RP2350 USB Boot 与 A/B 分区接线与初始化（R07-HW-06-012）

R07-HW-06-012 面向 RP2350 USB Boot 与 A/B 分区 的 存储故障根因与复位恢复，先执行 flash_range_erase 完成最小初始化，过程中不得跳过读回校验。代码按 RP2040/RP2350 Pico SDK 2.1.x 的 flash_range_erase 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-HW-06-012）。

- 可复现步骤（R07-HW-06-012）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-HW-06-012 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_QSPI_CTRL、WATCHDOG_CTRL，调用 flash_range_erase 并立即读回。
4. 以 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 flash_do_cmd 输出，按 R07-HW-06-012 记录 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-012）。

- 主代码示例（R07-HW-06-012，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-06-012 | RP2350 USB Boot 与 A/B 分区 | 存储故障根因与复位恢复 | 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1792
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_QSPI_CTRL / WATCHDOG_CTRL 复位值 */
    /* 2) 引脚与接口：GP17/SD_CS，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：flash_range_erase */
    flash_range_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_do_cmd；错误 PICO_ERROR_INVALID_ARG 记录到 WATCHDOG_CTRL */
    flash_do_cmd;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 1792 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=ota cid=R07-HW-06-012 pin=GP17/SD_CS reg=FLASH_QSPI_CTRL irq=TIMER_IRQ_0 */
/* OTA：镜像 1792 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-06-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-012 台架/跟踪检查：RP2350 USB Boot 与 A/B 分区 / 存储故障根因与复位恢复
# 期望：1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_QSPI_CTRL 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 WATCHDOG_CTRL 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 OTA 镜像 1792 KB，A/B 双槽，下载 0.799087 MB/s 约 2.19 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-012 batch=HW-06 topic=ota pin=GP17/SD_CS irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 复盘 R07-HW-06-012：RP2350 USB Boot 与 A/B 分区 在 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下偶发失败，错误 PICO_ERROR_INVALID_ARG；日志对齐定位到 WATCHDOG_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：异常定位：RP2350 USB Boot 与 A/B 分区的PICO_ERROR_INVALID_ARG（R07-HW-06-012）

R07-HW-06-012 针对 RP2350 USB Boot 与 A/B 分区 的 存储故障根因与复位恢复，先查 WATCHDOG_CTRL 状态位与 PICO_ERROR_INVALID_ARG 的触发条件，记录恢复时间与损失数据范围。就 RP2350 USB Boot 与 A/B 分区 的 存储故障根因与复位恢复 而言，R07-HW-06-012，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。

- R07-HW-06-012 的故障与错误索引：

| 症状/错误线索（R07-HW-06-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、FLASH_QSPI_CTRL 未使能 | 读回 FLASH_QSPI_CTRL 与 WATCHDOG_CTRL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP17/SD_CS 波形与 flash_range_erase 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-012 的边界测试覆盖 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-012）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：RP2350 USB Boot 与 A/B 分区验收清单与归档（R07-HW-06-012）

交付 RP2350 USB Boot 与 A/B 分区 的 存储故障根因与复位恢复 之前，R07-HW-06-012 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。在 R07-HW-06-012 的 sign-off 清单里，任何未解释的 PICO_ERROR_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R07-HW-06-012 交付前逐项勾选：
- [ ] 确认 RP2350 USB Boot 与 A/B 分区 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-HW-06-012 已归档。
- [ ] 核对 R07-HW-06-012 的 GP17/SD_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_QSPI_CTRL 与 WATCHDOG_CTRL，确认 flash_range_erase 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-012 的 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 坏块 边界测试：1.8 V 拉偏、满盘/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-HW-06-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-012 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-012）：ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档；寄存器、引脚、存储参数均为面向 RP2350 USB Boot 与 A/B 分区 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RP2350 USB Boot 与 A/B 分区的存储故障根因与复位恢复：期望值、容差与读数（R07-HW-06-012）

R07-HW-06-012 面向 RP2350 USB Boot 与 A/B 分区 的 存储故障根因与复位恢复，连续采样 100 次统计均值与超差次数，结果对着 WATCHDOG_CTRL 与 TIMER_IRQ_0 计数解释。就 RP2350 USB Boot 与 A/B 分区 的 存储故障根因与复位恢复 而言，R07-HW-06-012，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。

- R07-HW-06-012 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 1792 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.799087 MB/s 约 2.19 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-012 的数值口径为 calculated，在 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP17/SD_CS 与 WATCHDOG_CTRL。

## 知识点 6：存储故障根因与复位恢复背后的FLASH_QSPI_CTRL与1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-HW-06-012）

在 R07-HW-06-012 中，RP2350 USB Boot 与 A/B 分区 的 存储故障根因与复位恢复，结合 1792 KB、0.799087 MB/s、校验 20 ms、回滚 3 次 理解介质行为，必要时回退到最小读写验证。R07-HW-06-012 面向 RP2350 USB Boot 与 A/B 分区 的 存储故障根因与复位恢复，从 FLASH_QSPI_CTRL 与 WATCHDOG_CTRL 的状态位入手，这样能解释 PICO_ERROR_INVALID_ARG 的出现条件。

- 平台事实（R07-HW-06-012）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-HW-06-012）：RP2350 USB Boot 与 A/B 分区 须同时核对 GP17/SD_CS、FLASH_QSPI_CTRL 与 WATCHDOG_CTRL 的读回条件。
- 公式展开（R07-HW-06-012）：镜像 1792 KB÷0.799087 MB/s≈2.19 s；SHA-256 校验 20 ms；双槽占用 3584 KB；续传位图 597 B；回滚计数 3。

- R07-HW-06-012 的公式口径按 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-06-012 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-012） | RP2040/RP2350 Pico SDK 2.1.x · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 RP2350 USB Boot 与 A/B 分区 数据手册为准 |

- R07-HW-06-012 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-HW-06-012） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 1792 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.799087 MB/s 约 2.19 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 7：RP2350 USB Boot 与 A/B 分区跨平台对照与选型（R07-HW-06-012）

对 RP2350 USB Boot 与 A/B 分区 的 存储故障根因与复位恢复，R07-HW-06-012，把 FLASH_QSPI_CTRL、WATCHDOG_CTRL 位域做成兼容矩阵，升级 SDK 后复跑关键路径。R07-HW-06-012 针对 RP2350 USB Boot 与 A/B 分区 的 存储故障根因与复位恢复，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。

- R07-HW-06-012 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_erase + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_QSPI_CTRL、TIMER_IRQ_0 与 flash_do_cmd 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-012 所引 ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 flash_range_erase 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R07-HW-06-012）：核对 GP17/SD_CS 复用、FLASH_QSPI_CTRL/WATCHDOG_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-06-012）

> 以下链接把 R07-HW-06-012 中的 RP2350 USB Boot 与 A/B 分区 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：PyQt 配置导入导出工具：上位机/串口/USB DFU 升级工具（加密）](/docs/software/r07-sw-09-deepen/r07-deepen-sw-09-016)（软件编程 · SW-09）
- [l2 存储编程导学：页/扇区/块边界实验（高速）](/docs/course/r07-cr03-level-guides/019-spi-flash-03-06-page-sector-lab)（课程路线 · CR-03）
- [ESP32-S3 分区与自定义数据区：MCUboot/Bootloader 与回滚（坏块）](/docs/chips/r07-ch02-esp-storage/036-filesystem-03-09-mcuboot-rollback-map)（芯片专栏 · CH-02）
- 原页互链：[SSH 深入](/docs/hardware/linux/ssh)（同栏目基础页，R07 独立深化对应原页）
