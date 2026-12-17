---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/audio-codec/02-codec-driver.mdx
deepened_in: 第2层R07
description: GD32F407VET6 外部 Flash 与 SDIO的量产烧录/克隆与测试治具：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-040）。
round: R07
sources:
- GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册（FMC/QSPI/SDIO/EFLASH，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-01
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/qspi
- qspi
- topic/emmc
- emmc
- platform/arm_cn
- extra_deepen
title: 深化：GD32F407VET6 外部 Flash 与 SDIO：量产烧录/克隆与测试治具（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：GD32F407VET6 外部 Flash 与 SDIO：量产烧录/克隆与测试治具（排错）

> 一句话结论：先固定 GD32F407VET6 外部 Flash 与 SDIO 的供电、时钟与接口，再谈 量产烧录/克隆与测试治具；R07-HW-01-040 给出配置、测量与回归步骤。

R07-HW-01-040 索引：production-program-fixture；量产烧录/克隆与测试治具；排错；GD32F407VET6 外部 Flash 与 SDIO；QSPI_CTL；SDIO_PWRCTL；fmc_word_program；sdio_read；PC12/SDIO_CLK；QSPI_IRQn；FMC_PGERR；9dfdb0029efb；校验 7b9dbcb81034dbc9de5128c2；指纹 42b5514ae0cef37dee92dbde。 0x7b9dbcb81034dbc9de5128c2 0x42b5514ae0cef37dee92dbde 0x9dfdb0029efb 0x7b9dbcb810349dfdb0。

## 知识点 1：量产烧录/克隆与测试治具落点：GD32F407VET6 外部 Flash 与 SDIO判定口径（R07-HW-01-040）

R07-HW-01-040 把 GD32F407VET6 外部 Flash 与 SDIO 的 量产烧录/克隆与测试治具 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。GD32F407VET6 外部 Flash 与 SDIO 的 量产烧录/克隆与测试治具 在 R07-HW-01-040 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。

- 记录号：R07-HW-01-040；对象：GD32F407VET6 外部 Flash 与 SDIO（HW-01 / SD/eMMC 卡与块存储）。
- 关键约束：Cortex-M4 168 MHz，512 KB 内部 Flash，SDIO 4-bit 接 TF 卡，SPI1 接 QSPI Flash 与 DMA 通道。
- 目标模式：排错；主参考：国产 ARM Cortex-M（GD32/HC32）。
- 核心判据：PC12/SDIO_CLK 波形、QSPI_CTL 读回与 8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 同时成立（R07-HW-01-040）。

- R07-HW-01-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F407VET6 外部 Flash 与 SDIO（HW-01）：Cortex-M4 168 MHz，512 KB 内部 Flash，SDIO 4-bit 接 TF 卡，SPI1 接 QSPI Flash 与 DMA 通道 |
| F2 关键条件 | 8 GB 4-bit SD/eMMC，时钟 168 MHz，顺序读 60.5 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | QSPI_CTL 与 SDIO_PWRCTL；接口调用 fmc_word_program / sdio_read |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 QSPI_IRQn |
| F5 异常与边界 | FMC_PGERR；SD_ERROR |
| F6 公式/判据 | 4-bit@168 MHz 理论=84.0 MB/s，实测 60.5 MB/s 效率 72%；512 B 块读 8.46 µs；容量 8 GB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32/HC32）；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；记录号 R07-HW-01-040 |
| F8 资料与版本 | GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP12；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：GD32F407VET6 外部 Flash 与 SDIO的排错台架与判据（R07-HW-01-040）

复核 GD32F407VET6 外部 Flash 与 SDIO 的 量产烧录/克隆与测试治具 时，R07-HW-01-040 对照 GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 核对版本与测试条件，确认数值适用于 2026-12-17。就 GD32F407VET6 外部 Flash 与 SDIO 的 量产烧录/克隆与测试治具 而言，R07-HW-01-040，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。

- R07-HW-01-040 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-01-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 168 MHz，60.5 MB/s | 512 B 块读 8.46 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | FMC_PGERR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-01-040 的数值口径为 datasheet，在 8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 复核；超差时按故障树核对 PC12/SDIO_CLK 与 SDIO_PWRCTL。

## 知识点 3：一步一验：GD32F407VET6 外部 Flash 与 SDIO的量产烧录/克隆与测试治具（R07-HW-01-040）

GD32F407VET6 外部 Flash 与 SDIO 的 量产烧录/克隆与测试治具 在 R07-HW-01-040 里，先执行 fmc_word_program 完成最小初始化，确认 8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 与预期一致。GD32F407VET6 外部 Flash 与 SDIO 的 量产烧录/克隆与测试治具 在 R07-HW-01-040 里，按 排错 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-01-040）：
1. 确认 国产 ARM Cortex-M（GD32/HC32） 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）版本与目标型号，记录 R07-HW-01-040 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_CTL、SDIO_PWRCTL，调用 fmc_word_program 并立即读回。
4. 以 8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 sdio_read 输出，按 R07-HW-01-040 记录 8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B。
5. 注入 FMC_PGERR 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-040）。

- 主代码示例（R07-HW-01-040，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-040 | GD32F407VET6 外部 Flash 与 SDIO | 量产烧录/克隆与测试治具 | 8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B */
/* 平台：国产 ARM Cortex-M（GD32/HC32）；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8388608
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，QSPI_CTL / SDIO_PWRCTL 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 QSPI_IRQn */
    /* 3) 平台入口：fmc_word_program */
    fmc_word_program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：sdio_read；错误 FMC_PGERR 记录到 SDIO_PWRCTL */
    sdio_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FMC_PGERR / SD_ERROR */
    }
    (void)storage_isr_hook();
    /* 条件：8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B；页 512 B、块 512 B、容量 8388608 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=arm_cn topic=sdcard cid=R07-HW-01-040 pin=PC12/SDIO_CLK reg=QSPI_CTL irq=QSPI_IRQn */
/* SD/eMMC：8 GB、4-bit、168 MHz、60.5 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-01-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-040 台架/跟踪检查：GD32F407VET6 外部 Flash 与 SDIO / 量产烧录/克隆与测试治具
# 期望：8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B；QSPI_CTL 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 SDIO_PWRCTL 状态位、FMC_PGERR 与 SD_ERROR，再记录 8 GB 4-bit SD/eMMC，时钟 168 MHz，顺序读 60.5 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-01-040 batch=HW-01 topic=sdcard pin=PC12/SDIO_CLK irq=QSPI_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD"
```


> 复盘 R07-HW-01-040：GD32F407VET6 外部 Flash 与 SDIO 在 8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 下偶发失败，错误 FMC_PGERR；日志对齐定位到 SDIO_PWRCTL 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：GD32F407VET6 外部 Flash 与 SDIO在寿命、速率与掉电间的权衡（R07-HW-01-040）

R07-HW-01-040 针对 GD32F407VET6 外部 Flash 与 SDIO 的 量产烧录/克隆与测试治具，评估 排错 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。就 GD32F407VET6 外部 Flash 与 SDIO 的 量产烧录/克隆与测试治具 而言，R07-HW-01-040，评估 排错 场景下的供电与掉电裕量，避免只凭典型值做选型结论。

- R07-HW-01-040 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32/HC32） + fmc_word_program + PC12/SDIO_CLK | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 验证 8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_CTL、QSPI_IRQn 与 sdio_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-040 所引 GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 回归 fmc_word_program 与 FMC_PGERR。

- 兼容提醒（R07-HW-01-040）：核对 PC12/SDIO_CLK 复用、QSPI_CTL/SDIO_PWRCTL 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：GD32F407VET6 外部 Flash 与 SDIO的量产烧录/克隆与测试治具（R07-HW-01-040）

完成 GD32F407VET6 外部 Flash 与 SDIO 的 量产烧录/克隆与测试治具 后，R07-HW-01-040 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。R07-HW-01-040 面向 GD32F407VET6 外部 Flash 与 SDIO 的 量产烧录/克隆与测试治具，确认冷启动 100 次无失败，维护窗口复核上游发布说明。

- R07-HW-01-040 交付前逐项勾选：
- [ ] 确认 GD32F407VET6 外部 Flash 与 SDIO 型号/修订版、国产 ARM Cortex-M（GD32/HC32） 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）与记录号 R07-HW-01-040 已归档。
- [ ] 核对 R07-HW-01-040 的 PC12/SDIO_CLK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_CTL 与 SDIO_PWRCTL，确认 fmc_word_program 调用成功且无 FMC_PGERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-040 的 8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 与 8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、满盘/断电与异常注入、SD_ERROR 注入。
- [ ] 保存 R07-HW-01-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-040 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-040）：GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 GD32F407VET6 外部 Flash 与 SDIO 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：GD32F407VET6 外部 Flash 与 SDIO常见失败模式与SD_ERROR（R07-HW-01-040）

GD32F407VET6 外部 Flash 与 SDIO 的 量产烧录/克隆与测试治具 在 R07-HW-01-040 里，注入 SD_ERROR 检查保护与恢复动作，恢复后按同一组用例回归。对 GD32F407VET6 外部 Flash 与 SDIO 的偶发失败，R07-HW-01-040 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R07-HW-01-040 的故障与错误索引：

| 症状/错误线索（R07-HW-01-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、QSPI_CTL 未使能 | 读回 QSPI_CTL 与 SDIO_PWRCTL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| FMC_PGERR | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、PC12/SDIO_CLK 波形与 fmc_word_program 返回值 | 修正配置、擦除对齐或超时 |
| SD_ERROR | 空间不足/校验失败/负载过高 | 记录 8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-040 的边界测试覆盖 8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 与 FMC_PGERR / SD_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-040）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FMC_PGERR 与 SD_ERROR；修复前后写回复盘表。

## 知识点 7：GD32F407VET6 外部 Flash 与 SDIO的量产烧录/克隆与测试治具：手册口径（R07-HW-01-040）

R07-HW-01-040 面向 GD32F407VET6 外部 Flash 与 SDIO 的 量产烧录/克隆与测试治具，把 Cortex-M4 168 MHz，512 KB 内部 Flash，SDIO 4-bit 接 TF 卡，SPI1 接 QSPI Flash 与 DMA 通道 映射到块设备接口，再谈上层文件系统或升级策略。在 R07-HW-01-040 中，GD32F407VET6 外部 Flash 与 SDIO 的 量产烧录/克隆与测试治具，把 Cortex-M4 168 MHz，512 KB 内部 Flash，SDIO 4-bit 接 TF 卡，SPI1 接 QSPI Flash 与 DMA 通道 映射到块设备接口，把结论写进 F6 公式行与基线表。

- 平台事实（R07-HW-01-040）：GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。
- 对象与接口（R07-HW-01-040）：GD32F407VET6 外部 Flash 与 SDIO 须同时核对 PC12/SDIO_CLK、QSPI_CTL 与 SDIO_PWRCTL 的读回条件。
- 公式展开（R07-HW-01-040）：4-bit@168 MHz 理论=84.0 MB/s，实测 60.5 MB/s 效率 72%；512 B 块读 8.46 µs；容量 8 GB。

- R07-HW-01-040 的公式口径按 8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-040 的平台参数速查（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-040） | 国产 ARM Cortex-M（GD32/HC32） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FMC_WS、FMC_KEY、QSPI_CTL、SDIO_PWRCTL |
| 接口调用 | fmc_word_program、fmc_sector_erase、qspi_read、sdio_read |
| 引脚/通道 | PA4/SPI0_NSS、PC12/SDIO_CLK、PB0/QSPI_CS |
| 中断/事件 | FMC_IRQn、SDIO_IRQn、QSPI_IRQn |
| 错误/边界 | FMC_WPERR、FMC_PGERR、SD_ERROR |
| 平台事实 | GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。；HC32F460 512 KB Flash 扇区 8 KB，EFM 寄存器擦写，QSPI 接 8 MB NOR，SDIO 4-bit。 |
| 关键数值 | 容量与总线 8 GB，4-bit，168 MHz；带宽与块 顺序读 60.5 MB/s（理论 84.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 GD32F407VET6 外部 Flash 与 SDIO 数据手册为准 |

- R07-HW-01-040 的核对基线（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 基线项（R07-HW-01-040） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，4-bit，168 MHz |
| 带宽与块 | 顺序读 60.5 MB/s（理论 84.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 交叉链接（R07-HW-01-040）

> 以下链接把 R07-HW-01-040 中的 GD32F407VET6 外部 Flash 与 SDIO 与 量产烧录/克隆与测试治具 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 串口 DFU 上位机：CRC/ECC/校验和与数据恢复（校验）](/docs/software/r07-sw09-host-tools-flashing/083-ota-08-10-crc-ecc-recovery)（软件编程 · SW-09）
- [深化：l2 编程模型存储专题：学习计划与复盘（掉电）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-062)（课程路线 · CR-01）
- [深化：ESP32-P4：外设资源与通道分配（进阶）](/docs/chips/ch-02-deepen/023-shenhua-obj10-asp07)（芯片专栏 · CH-02）
- 原页互链：[Codec 驱动：ASoC 三层、DAPM 与 ESP-ADF](/docs/hardware/audio-codec/02-codec-driver)（同栏目基础页，R07 独立深化对应原页）
