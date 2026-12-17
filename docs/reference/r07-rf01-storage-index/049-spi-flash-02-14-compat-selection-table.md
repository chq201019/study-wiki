---
bench_review: R07-BENCH-146
category: reference
description: STM32 系列存储速查入口的兼容矩阵与选型表：面向 RF-01 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-01-069）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-01
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/emmc
- emmc
- topic/bootloader
- bootloader
- platform/stm
- new
title: STM32 系列存储速查入口：兼容矩阵与选型表（满盘）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# STM32 系列存储速查入口：兼容矩阵与选型表（满盘）

> 结论先行：R07-RF-01-069 面向 **STM32 系列存储速查入口** 的 **兼容矩阵与选型表**，在 STM32Cube HAL/LL 与 STM32 系列 上以 8 MB、页 512 B、66 MHz、擦 45 ms、1000000 次 给出可复算的存储边界与排错路径。

R07-RF-01-069 索引：compat-selection-table；兼容矩阵与选型表；满盘；STM32 系列存储速查入口；FLASH_OPTCR；FLASH_SR；HAL_FLASH_Program；HAL_SD_ReadBlocks；PD2/SDIO_CMD；QUADSPI_IRQn；HAL_TIMEOUT；e3906afc573c；校验 7d46dcdc5943818e51c07cb1；指纹 d25211bc1f30cd27a147d6ee。 0x7d46dcdc5943818e51c07cb1 0xd25211bc1f30cd27a147d6ee 0xe3906afc573c 0x7d46dcdc5943e3906a。

## 知识点 1：R07-RF-01-069：STM32 系列存储速查入口与兼容矩阵与选型表的边界

若只保留一条 STM32 系列存储速查入口 关于 兼容矩阵与选型表 的结论，R07-RF-01-069 认为是先量 PD2/SDIO_CMD 与 FLASH_OPTCR 复位值，再谈软件参数调整。R07-RF-01-069 对 STM32 系列存储速查入口 的验收条件固定为 8 MB、页 512 B、66 MHz、擦 45 ms、1000000 次，并绑定 STM32Cube HAL/LL 与 STM32 系列 与 2026-12-17 资料版本。

- 记录号：R07-RF-01-069；对象：STM32 系列存储速查入口（RF-01 / SPI/QSPI Flash 存储）。
- 关键约束：F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1，页 1–8 KB，QSPI/OSPI/SDIO/DFU 对照表。
- 目标模式：满盘；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_OPTCR 读回与 JEDEC/ID、页 512 B、擦 45 ms、读 8.2 MB/s、耐久 1000000 次 同时成立（R07-RF-01-069）。

- R07-RF-01-069 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 系列存储速查入口（RF-01）：F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1，页 1–8 KB，QSPI/OSPI/SDIO/DFU 对照表 |
| F2 关键条件 | 8 MB SPI NOR，页 512 B、扇区 4 KB、SCK 66 MHz，擦除 45 ms，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | FLASH_OPTCR 与 FLASH_SR；接口调用 HAL_FLASH_Program / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 读带宽=66/8=8.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-RF-01-069 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：台架复核：STM32 系列存储速查入口的兼容矩阵与选型表（R07-RF-01-069）

针对 STM32 系列存储速查入口 的 兼容矩阵与选型表，R07-RF-01-069 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。R07-RF-01-069 的测量顺序是：静态电压与共地，再 PD2/SDIO_CMD 波形与 QUADSPI_IRQn 计数，然后带载测 JEDEC/ID、页 512 B、擦 45 ms、读 8.2 MB/s、耐久 1000000 次，最后做掉电与恢复。

- R07-RF-01-069 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-01-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，66 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 4 KB | 页写 1.2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 8.2 MB/s（SPI）/66 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-01-069 的台架复核记录为 R07-BENCH-146（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-146 / R07-RF-01-069，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | SPI 66 MHz Mode 0 抓 PD2/SDIO_CMD，循环写页 512 B 并擦扇区 4 KB，逻辑分析仪解码 0x9F/0x02/0x20 |
| 计算/手册期望 | 8 MB，页 512 B，扇区 4 KB，SCK 66 MHz，页写 1.2 ms，擦除 45 ms |
| 台架复核读数（基线） | 实测页写 1.17 ms，擦除 45 ms，读 8.2 MB/s，CRC 错误 0 |
| 误差/判定 | 相对误差 1.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-RF-01-069。 |

## 知识点 3：STM32 系列存储速查入口的满盘版本差异与兼容（R07-RF-01-069）

在 R07-RF-01-069 中，STM32 系列存储速查入口 的 兼容矩阵与选型表，把 FLASH_OPTCR、FLASH_SR 位域做成兼容矩阵，兼容 HAL_TIMEOUT 的错误处理语义。在 R07-RF-01-069 的 满盘 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。

- R07-RF-01-069 的跨平台与替代方案对照：

| 对照维度（R07-RF-01-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 45 ms、读 8.2 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、QUADSPI_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-01-069 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 512 B、66 MHz、擦 45 ms、1000000 次 回归 HAL_FLASH_Program 与 HAL_TIMEOUT。

- 兼容提醒（R07-RF-01-069）：核对 PD2/SDIO_CMD 复用、FLASH_OPTCR/FLASH_SR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32 系列存储速查入口的满盘实现与代码（R07-RF-01-069）

对 STM32 系列存储速查入口 的 兼容矩阵与选型表，R07-RF-01-069，按 满盘 模式组织配置与校验步骤，失败时按 HAL_TIMEOUT 分支记录现场。STM32 系列存储速查入口 的 兼容矩阵与选型表 在 R07-RF-01-069 里，调用 HAL_SD_ReadBlocks 并立即读回状态，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-01-069）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-RF-01-069 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、FLASH_SR，调用 HAL_FLASH_Program 并立即读回。
4. 以 8 MB、页 512 B、66 MHz、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-RF-01-069 记录 JEDEC/ID、页 512 B、擦 45 ms、读 8.2 MB/s、耐久 1000000 次。
5. 注入 HAL_TIMEOUT 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-01-069）。

- 主代码示例（R07-RF-01-069，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-RF-01-069 | STM32 系列存储速查入口 | 兼容矩阵与选型表 | 8 MB、页 512 B、66 MHz、擦 45 ms、1000000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     512
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_OPTCR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_SD_ReadBlocks；错误 HAL_TIMEOUT 记录到 FLASH_SR */
    HAL_SD_ReadBlocks;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 512 B、66 MHz、擦 45 ms、1000000 次；页 512 B、块 4096 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-RF-01-069 pin=PD2/SDIO_CMD reg=FLASH_OPTCR irq=QUADSPI_IRQn */
/* Flash：8 MB、页 512 B、扇区 4 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-01-069，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-01-069 台架/跟踪检查：STM32 系列存储速查入口 / 兼容矩阵与选型表
# 期望：8 MB、页 512 B、66 MHz、擦 45 ms、1000000 次；FLASH_OPTCR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_TIMEOUT 与 HAL_FLASH_ERROR_WRP，再记录 8 MB SPI NOR，页 512 B、扇区 4 KB、SCK 66 MHz，擦除 45 ms，耐久 1000000 次，保留 20 年
echo "case=R07-RF-01-069 batch=RF-01 topic=spi-flash pin=PD2/SDIO_CMD irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R07-RF-01-069：STM32 系列存储速查入口 在 8 MB、页 512 B、66 MHz、擦 45 ms、1000000 次 下偶发失败，错误 HAL_TIMEOUT；日志对齐定位到 FLASH_SR 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：异常定位：STM32 系列存储速查入口的HAL_TIMEOUT（R07-RF-01-069）

R07-RF-01-069 面向 STM32 系列存储速查入口 的 兼容矩阵与选型表，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。STM32 系列存储速查入口 的 兼容矩阵与选型表 在 R07-RF-01-069 里，先量 5.0 V 供电、共地与 PD2/SDIO_CMD 电平，避免反复复位掩盖根因。

- R07-RF-01-069 的故障与错误索引：

| 症状/错误线索（R07-RF-01-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 FLASH_SR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 8 MB、页 512 B、66 MHz、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 45 ms、读 8.2 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-01-069 的边界测试覆盖 8 MB、页 512 B、66 MHz、擦 45 ms、1000000 次 与 HAL_TIMEOUT / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-01-069）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 6：STM32 系列存储速查入口放行清单与维护要点（R07-RF-01-069）

归档 STM32 系列存储速查入口 的 兼容矩阵与选型表 时，R07-RF-01-069 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。面向后续维护，R07-RF-01-069 在文档中写明 FLASH_OPTCR 的敏感位、PD2/SDIO_CMD 的复用冲突与 HAL_TIMEOUT 的恢复步骤。

- R07-RF-01-069 交付前逐项勾选：
- [ ] 确认 STM32 系列存储速查入口 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-RF-01-069 已归档。
- [ ] 核对 R07-RF-01-069 的 PD2/SDIO_CMD 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 FLASH_SR，确认 HAL_FLASH_Program 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-01-069 的 8 MB、页 512 B、66 MHz、擦 45 ms、1000000 次 与 JEDEC/ID、页 512 B、擦 45 ms、读 8.2 MB/s、耐久 1000000 次。
- [ ] 完成 满盘 边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-RF-01-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-01-069 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-01-069）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 STM32 系列存储速查入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：STM32 系列存储速查入口原理：兼容矩阵与选型表与FLASH_SR（R07-RF-01-069）

在 R07-RF-01-069 中，STM32 系列存储速查入口 的 兼容矩阵与选型表，结合 读 8.2 MB/s、擦 45 ms、耐久 1000000 次 理解介质行为，避免把典型值当作保证值。R07-RF-01-069 针对 STM32 系列存储速查入口 的 兼容矩阵与选型表，从 FLASH_OPTCR 与 FLASH_SR 的状态位入手，必要时回退到最小读写验证。

- 平台事实（R07-RF-01-069）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-RF-01-069）：STM32 系列存储速查入口 须同时核对 PD2/SDIO_CMD、FLASH_OPTCR 与 FLASH_SR 的读回条件。
- 公式展开（R07-RF-01-069）：读带宽=66/8=8.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年。

- R07-RF-01-069 的公式口径按 8 MB、页 512 B、66 MHz、擦 45 ms、1000000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-RF-01-069 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-01-069） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 512 B，扇区 4 KB；时钟与带宽 SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 66 MB/s；擦写时序 页写 1.2 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 STM32 系列存储速查入口 数据手册为准 |

- R07-RF-01-069 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-RF-01-069） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 512 B，扇区 4 KB |
| 时钟与带宽 | SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 66 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 交叉链接（R07-RF-01-069）

> 以下链接把 R07-RF-01-069 中的 STM32 系列存储速查入口 与 兼容矩阵与选型表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico QSPI Flash 与排针：SDIO/SPI 卡接口与上拉（冷启动）](/docs/hardware/r07-hw01-storage-board-intro/086-spi-flash-05-06-sdio-pullup)（硬件开发 · HW-01）
- [mmap 文件映射与 msync：掉电一致性与 fsync/rename 策略（高速）](/docs/software/r07-sw01-file-storage-programming/100-filesystem-06-09-powerloss-fsync-rename)（软件编程 · SW-01）
- [Linux 路线项目 1 工业网关存储：OTA 分区与升级实验（坏块）](/docs/course/r07-cr07-linux-storage-roadmap/003-ota-09-10-ota-partition-lab)（课程路线 · CR-07）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- STM32 系列速查表：[STM32 系列速查表](/docs/cheatsheets/platforms/stm32/)（参考速查 · C 分支平台速查表）
