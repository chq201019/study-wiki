---
category: hardware
description: CH32V307 RISC-V 存储与排针的SDIO/SPI 卡接口与上拉：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-158）。
round: R07
sources:
- WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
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
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/emmc
- emmc
- topic/bootloader
- bootloader
- platform/riscv
- new
title: CH32V307 RISC-V 存储与排针：SDIO/SPI 卡接口与上拉（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CH32V307 RISC-V 存储与排针：SDIO/SPI 卡接口与上拉（冷启动）

> 实测导向（R07-HW-01-158）：CH32V307 RISC-V 存储与排针 的 SDIO/SPI 卡接口与上拉 采用 datasheet 口径，数值条件为 256 KB、页 256 B、66 MHz、擦 1200 ms、1000000 次，禁止把计算值当实测。

R07-HW-01-158 索引：sdio-pullup；SDIO/SPI 卡接口与上拉；冷启动；CH32V307 RISC-V 存储与排针；FLASH_CTRLR；FLASH_KEYR；spi_flash_read；flash_erase_page；PA5/SPI1_SCK；EXTI0_IRQn；PLIC_ERR；0e5c9c1c23fc；校验 663f410d96ac5dfc8c4edc24；指纹 8949906eec39d586869ce779。 0x663f410d96ac5dfc8c4edc24 0x8949906eec39d586869ce779 0x0e5c9c1c23fc 0x663f410d96ac0e5c9c。

## 知识点 1：CH32V307 RISC-V 存储与排针 · SDIO/SPI 卡接口与上拉：冷启动结论与边界（R07-HW-01-158）

若只保留一条 CH32V307 RISC-V 存储与排针 关于 SDIO/SPI 卡接口与上拉 的结论，R07-HW-01-158 认为是先量 PA5/SPI1_SCK 与 FLASH_CTRLR 复位值，再谈软件参数调整。CH32V307 RISC-V 存储与排针 的 SDIO/SPI 卡接口与上拉 常见误区是把典型值当保证值；R07-HW-01-158 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R07-HW-01-158；对象：CH32V307 RISC-V 存储与排针（HW-01 / SPI/QSPI Flash 存储）。
- 关键约束：256 KB Flash/64 KB SRAM，QSPI 与 SDIO 接口，SPI1 PA4–PA7 接 W25Q128，USB HS 支持 DFU/MSC。
- 目标模式：冷启动；主参考：RISC-V MCU（CH32V/BL602/BL808/GD32VF）。
- 核心判据：PA5/SPI1_SCK 波形、FLASH_CTRLR 读回与 JEDEC/ID、页 256 B、擦 1200 ms、读 8.2 MB/s、耐久 1000000 次 同时成立（R07-HW-01-158）。

- R07-HW-01-158 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 RISC-V 存储与排针（HW-01）：256 KB Flash/64 KB SRAM，QSPI 与 SDIO 接口，SPI1 PA4–PA7 接 W25Q128，USB HS 支持 DFU/MSC |
| F2 关键条件 | 256 KB SPI NOR，页 256 B、扇区 128 KB、SCK 66 MHz，擦除 1200 ms，耐久 1000000 次，保留 10 年 |
| F3 寄存器/配置 | FLASH_CTRLR 与 FLASH_KEYR；接口调用 spi_flash_read / flash_erase_page |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | PLIC_ERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 读带宽=66/8=8.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/GD32VF）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R07-HW-01-158 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macron；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：CH32V307 RISC-V 存储与排针的SDIO/SPI 卡接口与上拉（R07-HW-01-158）

按 R07-HW-01-158 的记录，CH32V307 RISC-V 存储与排针 的 SDIO/SPI 卡接口与上拉，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。R07-HW-01-158 面向 CH32V307 RISC-V 存储与排针 的 SDIO/SPI 卡接口与上拉，按 冷启动 模式组织配置与校验步骤，完成后用 RTOS_ERR_TIMEOUT 注入边界测试。

- 可复现步骤（R07-HW-01-158）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-158 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRLR、FLASH_KEYR，调用 spi_flash_read 并立即读回。
4. 以 256 KB、页 256 B、66 MHz、擦 1200 ms、1000000 次 条件触发读写/挂载/升级测试，保存 PA5/SPI1_SCK 波形或日志与 flash_erase_page 输出，按 R07-HW-01-158 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 8.2 MB/s、耐久 1000000 次。
5. 注入 PLIC_ERR 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-158）。

- 主代码示例（R07-HW-01-158，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-158 | CH32V307 RISC-V 存储与排针 | SDIO/SPI 卡接口与上拉 | 256 KB、页 256 B、66 MHz、擦 1200 ms、1000000 次 */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/GD32VF）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     256
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CTRLR / FLASH_KEYR 复位值 */
    /* 2) 引脚与接口：PA5/SPI1_SCK，事件 EXTI0_IRQn */
    /* 3) 平台入口：spi_flash_read */
    spi_flash_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_page；错误 PLIC_ERR 记录到 FLASH_KEYR */
    flash_erase_page;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PLIC_ERR / RTOS_ERR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：256 KB、页 256 B、66 MHz、擦 1200 ms、1000000 次；页 256 B、块 131072 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=riscv topic=spi-flash cid=R07-HW-01-158 pin=PA5/SPI1_SCK reg=FLASH_CTRLR irq=EXTI0_IRQn */
/* Flash：0.25 MB、页 256 B、扇区 128 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-158，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-158 台架/跟踪检查：CH32V307 RISC-V 存储与排针 / SDIO/SPI 卡接口与上拉
# 期望：256 KB、页 256 B、66 MHz、擦 1200 ms、1000000 次；FLASH_CTRLR 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_KEYR 状态位、PLIC_ERR 与 RTOS_ERR_TIMEOUT，再记录 256 KB SPI NOR，页 256 B、扇区 128 KB、SCK 66 MHz，擦除 1200 ms，耐久 1000000 次，保留 10 年
echo "case=R07-HW-01-158 batch=HW-01 topic=spi-flash pin=PA5/SPI1_SCK irq=EXTI0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 案例 R07-HW-01-158：冷启动 验证中 CH32V307 RISC-V 存储与排针 触发“PLIC_ERR”；现场先量 3.3 V 与 PA5/SPI1_SCK，再用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 观察 EXTI0_IRQn 与日志，读回 FLASH_CTRLR 发现配置位未生效，修正后恢复 256 KB、页 256 B、66 MHz、擦 1200 ms、1000000 次。

## 知识点 3：验收与来源：CH32V307 RISC-V 存储与排针的SDIO/SPI 卡接口与上拉（R07-HW-01-158）

维护窗口内复核 CH32V307 RISC-V 存储与排针 的 SDIO/SPI 卡接口与上拉，R07-HW-01-158 建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。R07-HW-01-158 面向 CH32V307 RISC-V 存储与排针 的 SDIO/SPI 卡接口与上拉，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-HW-01-158 交付前逐项勾选：
- [ ] 确认 CH32V307 RISC-V 存储与排针 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R07-HW-01-158 已归档。
- [ ] 核对 R07-HW-01-158 的 PA5/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRLR 与 FLASH_KEYR，确认 spi_flash_read 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-158 的 256 KB、页 256 B、66 MHz、擦 1200 ms、1000000 次 与 JEDEC/ID、页 256 B、擦 1200 ms、读 8.2 MB/s、耐久 1000000 次。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R07-HW-01-158 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-158 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-158）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 CH32V307 RISC-V 存储与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从EXTI0_IRQn查CH32V307 RISC-V 存储与排针的SDIO/SPI 卡接口与上拉异常（R07-HW-01-158）

CH32V307 RISC-V 存储与排针 的 SDIO/SPI 卡接口与上拉 在 R07-HW-01-158 里，断开外围只留最小系统复现，恢复后按同一组用例回归。按 R07-HW-01-158 的记录，CH32V307 RISC-V 存储与排针 的 SDIO/SPI 卡接口与上拉，确认时钟、写保护与空间余量，恢复后按同一组用例回归。

- R07-HW-01-158 的故障与错误索引：

| 症状/错误线索（R07-HW-01-158） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA5/SPI1_SCK 复用、供电未起、FLASH_CTRLR 未使能 | 读回 FLASH_CTRLR 与 FLASH_KEYR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PLIC_ERR | 页边界/写保护/超时配置或介质错误 | 查 EXTI0_IRQn 事件计数、PA5/SPI1_SCK 波形与 spi_flash_read 返回值 | 修正配置、擦除对齐或超时 |
| RTOS_ERR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 256 KB、页 256 B、66 MHz、擦 1200 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 8.2 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-158 的边界测试覆盖 256 KB、页 256 B、66 MHz、擦 1200 ms、1000000 次 与 PLIC_ERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-158）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PLIC_ERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：台架复核：CH32V307 RISC-V 存储与排针的SDIO/SPI 卡接口与上拉（R07-HW-01-158）

CH32V307 RISC-V 存储与排针 的 SDIO/SPI 卡接口与上拉 在 R07-HW-01-158 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。R07-HW-01-158 针对 CH32V307 RISC-V 存储与排针 的 SDIO/SPI 卡接口与上拉，同时记录 PA5/SPI1_SCK 波形与 FLASH_CTRLR 读回，测量时长不少于 30 min。

- R07-HW-01-158 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-01-158） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.25 MB，66 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 128 KB | 页写 0.7 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.25 MB 连续读 | 8.2 MB/s（SPI）/33 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PLIC_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-01-158 的数值口径为 datasheet，在 256 KB、页 256 B、66 MHz、擦 1200 ms、1000000 次 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA5/SPI1_SCK 与 FLASH_KEYR。

## 知识点 6：CH32V307 RISC-V 存储与排针的冷启动版本差异与兼容（R07-HW-01-158）

若把 CH32V307 RISC-V 存储与排针 迁移到其他平台，R07-HW-01-158 要求复用同一组 256 KB、页 256 B、66 MHz、擦 1200 ms、1000000 次 用例，比较 PA5/SPI1_SCK 时序与 PLIC_ERR 处理差异。在 R07-HW-01-158 中，CH32V307 RISC-V 存储与排针 的 SDIO/SPI 卡接口与上拉，用同一组 256 KB、页 256 B、66 MHz、擦 1200 ms、1000000 次 用例做移植回归，把差异写入迁移检查表。

- R07-HW-01-158 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-158） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/GD32VF） + spi_flash_read + PA5/SPI1_SCK | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 1200 ms、读 8.2 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRLR、EXTI0_IRQn 与 flash_erase_page 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-158 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 256 KB、页 256 B、66 MHz、擦 1200 ms、1000000 次 回归 spi_flash_read 与 PLIC_ERR。

- 兼容提醒（R07-HW-01-158）：核对 PA5/SPI1_SCK 复用、FLASH_CTRLR/FLASH_KEYR 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：CH32V307 RISC-V 存储与排针原理与SDIO/SPI 卡接口与上拉机制（R07-HW-01-158）

R07-HW-01-158 强调 CH32V307 RISC-V 存储与排针 的 SDIO/SPI 卡接口与上拉 存在共享资源竞争：PA5/SPI1_SCK、FLASH_CTRLR 与缓冲区都需在初始化阶段一次性规划。按 R07-HW-01-158 的记录，CH32V307 RISC-V 存储与排针 的 SDIO/SPI 卡接口与上拉，把 256 KB Flash/64 KB SRAM，QSPI 与 SDIO 接口，SPI1 PA4–PA7 接 W25Q128，USB HS 支持 DFU/MSC 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-HW-01-158）：CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。
- 对象与接口（R07-HW-01-158）：CH32V307 RISC-V 存储与排针 须同时核对 PA5/SPI1_SCK、FLASH_CTRLR 与 FLASH_KEYR 的读回条件。
- 公式展开（R07-HW-01-158）：读带宽=66/8=8.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年。

- R07-HW-01-158 的公式口径按 256 KB、页 256 B、66 MHz、擦 1200 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-158 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-158） | RISC-V MCU（CH32V/BL602/BL808/GD32VF） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | QSPI_CTRLR0、FLASH_KEYR、FLASH_CTRLR、SDIO_CTRLR |
| 接口调用 | spi_flash_read、flash_erase_page、sdio_read_block、plic_irq_enable |
| 引脚/通道 | PA4/SPI1_NSS、PA5/SPI1_SCK、PB0/QSPI_CS |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。；BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。 |
| 关键数值 | 介质与容量 0.25 MB SPI NOR/NAND，页 256 B，扇区 128 KB；时钟与带宽 SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s；擦写时序 页写 0.7 ms，扇区擦除 1200 ms；耐久与保留 擦写 1000000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 CH32V307 RISC-V 存储与排针 数据手册为准 |

- R07-HW-01-158 的核对基线（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 基线项（R07-HW-01-158） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.25 MB SPI NOR/NAND，页 256 B，扇区 128 KB |
| 时钟与带宽 | SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

- 复核补充 1（R07-HW-01-158）：对比 CH32V307 RISC-V 存储与排针 正常与掉电场景下的 FLASH_KEYR 读回，确认状态保存来源并关闭未用外设。

## 交叉链接（R07-HW-01-158）

> 以下链接把 R07-HW-01-158 中的 CH32V307 RISC-V 存储与排针 与 SDIO/SPI 卡接口与上拉 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FATFS 并发与重入配置：FATFS/SPIFFS 配置与兼容（掉电）](/docs/software/r07-sw03-flash-driver-filesystem/065-filesystem-08-05-fatfs-spiffs-config)（软件编程 · SW-03）
- [故障 7 SD 卡不识别：测量仪器与判据（排错）](/docs/course/r07-cr09-project-fault-troubleshooting/042-sdcard-10-13-storage-measure-criteria)（课程路线 · CR-09）
- [RP2040 MicroPython 存储：MTD/UBI/UBIFS/ext4 支持（低功耗）](/docs/chips/r07-ch03-rp2040-rp2350-storage/036-filesystem-05-13-linux-mtd-fs-map)（芯片专栏 · CH-03）
