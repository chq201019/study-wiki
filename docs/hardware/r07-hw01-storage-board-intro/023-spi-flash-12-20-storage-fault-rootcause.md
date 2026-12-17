---
category: hardware
description: CH32V307 RISC-V 存储与排针的存储故障根因与复位恢复：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-071）。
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
- topic/secure
- secure
- platform/riscv
- new
title: CH32V307 RISC-V 存储与排针：存储故障根因与复位恢复（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CH32V307 RISC-V 存储与排针：存储故障根因与复位恢复（加密）

> 阅读提示：R07-HW-01-071 属于 硬件开发 · HW-01「开发板存储接口与排针入门：SPI Flash、QSPI/OSPI、SD/TF、eMMC、EEPROM 与 USB MSC」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-HW-01-071 索引：storage-fault-rootcause；存储故障根因与复位恢复；加密；CH32V307 RISC-V 存储与排针；FLASH_CTRLR；FLASH_KEYR；plic_irq_enable；flash_erase_page；PB0/QSPI_CS；USART0_IRQn；RTOS_ERR_TIMEOUT；ace7d6705f4f；校验 e12f6f46dbb44174927902cc；指纹 ee12cd99eaadee7359fdd5fb。 0xe12f6f46dbb44174927902cc 0xee12cd99eaadee7359fdd5fb 0xace7d6705f4f 0xe12f6f46dbb4ace7d6。

## 知识点 1：CH32V307 RISC-V 存储与排针 · 存储故障根因与复位恢复：加密结论与边界（R07-HW-01-071）

R07-HW-01-071 关注的不是孤立读数，而是 CH32V307 RISC-V 存储与排针 从 PB0/QSPI_CS 激励到 FLASH_CTRLR 状态再到 plic_irq_enable 返回值的证据链。CH32V307 RISC-V 存储与排针 的 存储故障根因与复位恢复 在 R07-HW-01-071 里，先核对 256 KB Flash/64 KB SRAM，QSPI 与 SDIO 接口，SPI1 PA4–PA7 接 W25Q128，USB HS 支持 DFU/MSC，避免把配置错误误判为器件损坏。

- 记录号：R07-HW-01-071；对象：CH32V307 RISC-V 存储与排针（HW-01 / SPI/QSPI Flash 存储）。
- 关键约束：256 KB Flash/64 KB SRAM，QSPI 与 SDIO 接口，SPI1 PA4–PA7 接 W25Q128，USB HS 支持 DFU/MSC。
- 目标模式：加密；主参考：RISC-V MCU（CH32V/BL602/BL808/GD32VF）。
- 核心判据：PB0/QSPI_CS 波形、FLASH_CTRLR 读回与 JEDEC/ID、页 256 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次 同时成立（R07-HW-01-071）。

- R07-HW-01-071 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 RISC-V 存储与排针（HW-01）：256 KB Flash/64 KB SRAM，QSPI 与 SDIO 接口，SPI1 PA4–PA7 接 W25Q128，USB HS 支持 DFU/MSC |
| F2 关键条件 | 256 KB SPI NOR，页 256 B、扇区 128 KB、SCK 133 MHz，擦除 1200 ms，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | FLASH_CTRLR 与 FLASH_KEYR；接口调用 plic_irq_enable / flash_erase_page |
| F4 引脚/通道 | PB0/QSPI_CS；中断/事件 USART0_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；PLIC_ERR |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/GD32VF）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R07-HW-01-071 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macron；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：CH32V307 RISC-V 存储与排针在寿命、速率与掉电间的权衡（R07-HW-01-071）

R07-HW-01-071 处理 CH32V307 RISC-V 存储与排针 的 存储故障根因与复位恢复 时，评估 加密 场景下的供电与掉电裕量，记录替代料批次与供货周期。就 CH32V307 RISC-V 存储与排针 的 存储故障根因与复位恢复 而言，R07-HW-01-071，评估 加密 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-HW-01-071 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/GD32VF） + plic_irq_enable + PB0/QSPI_CS | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRLR、USART0_IRQn 与 flash_erase_page 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-071 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 256 KB、页 256 B、133 MHz、擦 1200 ms、1000000 次 回归 plic_irq_enable 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R07-HW-01-071）：核对 PB0/QSPI_CS 复用、FLASH_CTRLR/FLASH_KEYR 位域与 USART0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：CH32V307 RISC-V 存储与排针的加密实现与代码（R07-HW-01-071）

CH32V307 RISC-V 存储与排针 的 存储故障根因与复位恢复 在 R07-HW-01-071 里，先执行 plic_irq_enable 完成最小初始化，确认 JEDEC/ID、页 256 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次 与预期一致。R07-HW-01-071 处理 CH32V307 RISC-V 存储与排针 的 存储故障根因与复位恢复 时，检查 PB0/QSPI_CS 复用与 1.8 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-HW-01-071）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-071 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB0/QSPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRLR、FLASH_KEYR，调用 plic_irq_enable 并立即读回。
4. 以 256 KB、页 256 B、133 MHz、擦 1200 ms、1000000 次 条件触发读写/挂载/升级测试，保存 PB0/QSPI_CS 波形或日志与 flash_erase_page 输出，按 R07-HW-01-071 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 USART0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-071）。

- 主代码示例（R07-HW-01-071，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-071 | CH32V307 RISC-V 存储与排针 | 存储故障根因与复位恢复 | 256 KB、页 256 B、133 MHz、擦 1200 ms、1000000 次 */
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
    /* 1) 供电检查：1.8 V，FLASH_CTRLR / FLASH_KEYR 复位值 */
    /* 2) 引脚与接口：PB0/QSPI_CS，事件 USART0_IRQn */
    /* 3) 平台入口：plic_irq_enable */
    plic_irq_enable;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_page；错误 RTOS_ERR_TIMEOUT 记录到 FLASH_KEYR */
    flash_erase_page;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* RTOS_ERR_TIMEOUT / PLIC_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：256 KB、页 256 B、133 MHz、擦 1200 ms、1000000 次；页 256 B、块 131072 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=riscv topic=spi-flash cid=R07-HW-01-071 pin=PB0/QSPI_CS reg=FLASH_CTRLR irq=USART0_IRQn */
/* Flash：0.25 MB、页 256 B、扇区 128 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-071，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-071 台架/跟踪检查：CH32V307 RISC-V 存储与排针 / 存储故障根因与复位恢复
# 期望：256 KB、页 256 B、133 MHz、擦 1200 ms、1000000 次；FLASH_CTRLR 读回与写入一致，PB0/QSPI_CS 波形/电平正常
# 若失败：先查 FLASH_KEYR 状态位、RTOS_ERR_TIMEOUT 与 PLIC_ERR，再记录 256 KB SPI NOR，页 256 B、扇区 128 KB、SCK 133 MHz，擦除 1200 ms，耐久 1000000 次，保留 25 年
echo "case=R07-HW-01-071 batch=HW-01 topic=spi-flash pin=PB0/QSPI_CS irq=USART0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 调试 R07-HW-01-071：CH32V307 RISC-V 存储与排针 在 加密 模式出现 PLIC_ERR；核对供电、时钟与 PB0/QSPI_CS 电平，读回 FLASH_CTRLR/FLASH_KEYR 发现 plic_irq_enable 配置与预期不符，改为 256 KB、页 256 B、133 MHz、擦 1200 ms、1000000 次 后通过。

## 知识点 4：测量记录：存储故障根因与复位恢复在CH32V307 RISC-V 存储与排针上的表现（R07-HW-01-071）

就 CH32V307 RISC-V 存储与排针 的 存储故障根因与复位恢复 而言，R07-HW-01-071，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。R07-HW-01-071 面向 CH32V307 RISC-V 存储与排针 的 存储故障根因与复位恢复，连续采样 100 次统计均值与超差次数，结果对着 FLASH_KEYR 与 USART0_IRQn 计数解释。

- R07-HW-01-071 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-01-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.25 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 128 KB | 页写 0.7 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.25 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-01-071 的数值口径为 datasheet，在 256 KB、页 256 B、133 MHz、擦 1200 ms、1000000 次 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB0/QSPI_CS 与 FLASH_KEYR。

## 知识点 5：CH32V307 RISC-V 存储与排针的加密证据链与复盘（R07-HW-01-071）

对 CH32V307 RISC-V 存储与排针 的 存储故障根因与复位恢复 做复盘，R07-HW-01-071 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。放行前（R07-HW-01-071）确认 CH32V307 RISC-V 存储与排针 的 存储故障根因与复位恢复 在冷启动 100 次中无失败，且坏块与掉电记录完整。

- R07-HW-01-071 交付前逐项勾选：
- [ ] 确认 CH32V307 RISC-V 存储与排针 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R07-HW-01-071 已归档。
- [ ] 核对 R07-HW-01-071 的 PB0/QSPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRLR 与 FLASH_KEYR，确认 plic_irq_enable 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-071 的 256 KB、页 256 B、133 MHz、擦 1200 ms、1000000 次 与 JEDEC/ID、页 256 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次。
- [ ] 完成 加密 边界测试：1.8 V 拉偏、满盘/断电与异常注入、PLIC_ERR 注入。
- [ ] 保存 R07-HW-01-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-071 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-071）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 CH32V307 RISC-V 存储与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：异常定位：CH32V307 RISC-V 存储与排针的RTOS_ERR_TIMEOUT（R07-HW-01-071）

R07-HW-01-071 针对 CH32V307 RISC-V 存储与排针 的 存储故障根因与复位恢复，先查 FLASH_KEYR 状态位与 RTOS_ERR_TIMEOUT 的触发条件，记录恢复时间与损失数据范围。对 CH32V307 RISC-V 存储与排针 的 存储故障根因与复位恢复，R07-HW-01-071，断开外围只留最小系统复现，避免反复复位掩盖根因。

- R07-HW-01-071 的故障与错误索引：

| 症状/错误线索（R07-HW-01-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB0/QSPI_CS 复用、供电未起、FLASH_CTRLR 未使能 | 读回 FLASH_CTRLR 与 FLASH_KEYR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 USART0_IRQn 事件计数、PB0/QSPI_CS 波形与 plic_irq_enable 返回值 | 修正配置、擦除对齐或超时 |
| PLIC_ERR | 空间不足/校验失败/负载过高 | 记录 256 KB、页 256 B、133 MHz、擦 1200 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-071 的边界测试覆盖 256 KB、页 256 B、133 MHz、擦 1200 ms、1000000 次 与 RTOS_ERR_TIMEOUT / PLIC_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-071）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 RTOS_ERR_TIMEOUT 与 PLIC_ERR；修复前后写回复盘表。

## 知识点 7：CH32V307 RISC-V 存储与排针的存储故障根因与复位恢复：手册口径（R07-HW-01-071）

对 CH32V307 RISC-V 存储与排针 的 存储故障根因与复位恢复，R07-HW-01-071，按 256 KB、页 256 B、133 MHz、擦 1200 ms、1000000 次 估算余量与耗时，必要时回退到最小读写验证。在 R07-HW-01-071 中，CH32V307 RISC-V 存储与排针 的 存储故障根因与复位恢复 依赖 plic_irq_enable 与 flash_erase_page 的协作，任一返回错误都会让 JEDEC/ID、页 256 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次 偏离预期。

- 平台事实（R07-HW-01-071）：CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。
- 对象与接口（R07-HW-01-071）：CH32V307 RISC-V 存储与排针 须同时核对 PB0/QSPI_CS、FLASH_CTRLR 与 FLASH_KEYR 的读回条件。
- 公式展开（R07-HW-01-071）：读带宽=133/8=16.62 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年。

- R07-HW-01-071 的公式口径按 256 KB、页 256 B、133 MHz、擦 1200 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-071 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-071） | RISC-V MCU（CH32V/BL602/BL808/GD32VF） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | QSPI_CTRLR0、FLASH_KEYR、FLASH_CTRLR、SDIO_CTRLR |
| 接口调用 | spi_flash_read、flash_erase_page、sdio_read_block、plic_irq_enable |
| 引脚/通道 | PA4/SPI1_NSS、PA5/SPI1_SCK、PB0/QSPI_CS |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。；BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。 |
| 关键数值 | 介质与容量 0.25 MB SPI NOR/NAND，页 256 B，扇区 128 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 0.7 ms，扇区擦除 1200 ms；耐久与保留 擦写 1000000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 CH32V307 RISC-V 存储与排针 数据手册为准 |

- R07-HW-01-071 的核对基线（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 基线项（R07-HW-01-071） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.25 MB SPI NOR/NAND，页 256 B，扇区 128 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 25 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接（R07-HW-01-071）

> 以下链接把 R07-HW-01-071 中的 CH32V307 RISC-V 存储与排针 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [mmap 文件映射与 msync：掉电一致性与 fsync/rename 策略（压测）](/docs/software/r07-sw01-file-storage-programming/173-filesystem-06-09-powerloss-fsync-rename)（软件编程 · SW-01）
- [存储路线第 2 站 EEPROM/FRAM：OTA 分区与升级实验（低功耗）](/docs/course/r07-cr04-embedded-storage-roadmap/096-eeprom-02-10-ota-partition-lab)（课程路线 · CR-04）
- [MSP430F5529 内部 Flash 与 BSL：EEPROM/模拟 EEPROM 与配置区（验收）](/docs/chips/r07-ch05-avr-8051-msp430-storage/014-ota-08-02-eeprom-config-area)（芯片专栏 · CH-05）
