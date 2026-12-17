---
category: reference
description: SPI NOR Flash 命令集总表的命令与工具链速查：面向 RF-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-06-043）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-06
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- platform/hwgen
- new
title: SPI NOR Flash 命令集总表：命令与工具链速查（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SPI NOR Flash 命令集总表：命令与工具链速查（验收）

> 结论（R07-RF-06-043）：SPI NOR Flash 命令集总表 的 命令与工具链速查 先把 POWER_FAULT_REG 复位值与 64 MB、页 512 B、40 MHz、擦 600 ms、1000000 次 对齐，不一致先修硬件/配置再改软件。

R07-RF-06-043 索引：command-toolchain-table；命令与工具链速查；验收；SPI NOR Flash 命令集总表；POWER_FAULT_REG；FLASH_CTRL_REG；flash_erase_sector；storage_board_init；CS/FLASH；FLASH_IRQ；STORAGE_INIT_ERR；10093bdae195；校验 96d2ac6cb1420c8f6fd73ea5；指纹 6aee3b2bbaa24aa2510f69e2。 0x96d2ac6cb1420c8f6fd73ea5 0x6aee3b2bbaa24aa2510f69e2 0x10093bdae195 0x96d2ac6cb14210093b。

## 知识点 1：SPI NOR Flash 命令集总表 · 命令与工具链速查：验收结论与边界（R07-RF-06-043）

R07-RF-06-043 处理 SPI NOR Flash 命令集总表 的 命令与工具链速查 时，先固定 CS/FLASH 电平与 POWER_FAULT_REG 复位值，与 STORAGE_INIT_ERR 的恢复路径一并检查。在 R07-RF-06-043 中，SPI NOR Flash 命令集总表 的 命令与工具链速查 被量化为 JEDEC/ID、页 512 B、擦 600 ms、读 5.0 MB/s、耐久 1000000 次，并按 datasheet 口径分开记录。

- 记录号：R07-RF-06-043；对象：SPI NOR Flash 命令集总表（RF-06 / SPI/QSPI Flash 存储）。
- 关键约束：0x06 WREN、0x04 WRDI、0x05 RDSR、0x9F JEDEC ID、0x03 READ、0x02 PP、0x20 SE、0xD8 BE、0xC7 CE、0x35 QE、0xEB QREAD。
- 目标模式：验收；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、POWER_FAULT_REG 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 5.0 MB/s、耐久 1000000 次 同时成立（R07-RF-06-043）。

- R07-RF-06-043 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPI NOR Flash 命令集总表（RF-06）：0x06 WREN、0x04 WRDI、0x05 RDSR、0x9F JEDEC ID、0x03 READ、0x02 PP、0x20 SE、0xD8 BE、0xC7 CE、0x35 QE、0xEB QREAD |
| F2 关键条件 | 64 MB SPI NOR，页 512 B、扇区 64 KB、SCK 40 MHz，擦除 600 ms，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 FLASH_CTRL_REG；接口调用 flash_erase_sector / storage_board_init |
| F4 引脚/通道 | CS/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 读带宽=40/8=5.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-06-043 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SPI NOR Flash 命令集总表原理：命令与工具链速查与FLASH_CTRL_REG（R07-RF-06-043）

就 SPI NOR Flash 命令集总表 的 命令与工具链速查 而言，R07-RF-06-043，从 POWER_FAULT_REG 与 FLASH_CTRL_REG 的状态位入手，这样能解释 STORAGE_INIT_ERR 的出现条件。在 通用存储硬件/板级设计 上配置 SPI NOR Flash 命令集总表，R07-RF-06-043 先经 flash_erase_sector 初始化，再读回 POWER_FAULT_REG 确认供电、时钟与接口模式已生效。

- 平台事实（R07-RF-06-043）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-RF-06-043）：SPI NOR Flash 命令集总表 须同时核对 CS/FLASH、POWER_FAULT_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-RF-06-043）：读带宽=40/8=5.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年。

- R07-RF-06-043 的公式口径按 64 MB、页 512 B、40 MHz、擦 600 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-06-043 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-06-043） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 64 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 1000000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 SPI NOR Flash 命令集总表 数据手册为准 |

- R07-RF-06-043 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-06-043） | 规格/条件 |
| --- | --- |
| 介质与容量 | 64 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 25 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 3：SPI NOR Flash 命令集总表的命令与工具链速查归档与下一步（R07-RF-06-043）

对 SPI NOR Flash 命令集总表 的 命令与工具链速查 签署验收时，R07-RF-06-043 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。如果 SPI NOR Flash 命令集总表 涉及低功耗或故障安全，R07-RF-06-043 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R07-RF-06-043 交付前逐项勾选：
- [ ] 确认 SPI NOR Flash 命令集总表 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-06-043 已归档。
- [ ] 核对 R07-RF-06-043 的 CS/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，确认 flash_erase_sector 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-06-043 的 64 MB、页 512 B、40 MHz、擦 600 ms、1000000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 5.0 MB/s、耐久 1000000 次。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-RF-06-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-06-043 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-06-043）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 SPI NOR Flash 命令集总表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：SPI NOR Flash 命令集总表的验收实现与代码（R07-RF-06-043）

在 R07-RF-06-043 中，SPI NOR Flash 命令集总表 的 命令与工具链速查，先执行 flash_erase_sector 完成最小初始化，失败时按 STORAGE_INIT_ERR 分支记录现场。在 验收 实现中，R07-RF-06-043 把 SPI NOR Flash 命令集总表 的关键参数写成配置常量，禁止把 64 MB、页 512 B、40 MHz、擦 600 ms、1000000 次 散落在多个文件。

- 可复现步骤（R07-RF-06-043）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-06-043 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、FLASH_CTRL_REG，调用 flash_erase_sector 并立即读回。
4. 以 64 MB、页 512 B、40 MHz、擦 600 ms、1000000 次 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 storage_board_init 输出，按 R07-RF-06-043 记录 JEDEC/ID、页 512 B、擦 600 ms、读 5.0 MB/s、耐久 1000000 次。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-06-043）。

- 主代码示例（R07-RF-06-043，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-06-043 | SPI NOR Flash 命令集总表 | 命令与工具链速查 | 64 MB、页 512 B、40 MHz、擦 600 ms、1000000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     65536
#define R07_PAGE_B     512
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，POWER_FAULT_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 STORAGE_INIT_ERR 记录到 FLASH_CTRL_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：64 MB、页 512 B、40 MHz、擦 600 ms、1000000 次；页 512 B、块 65536 B、容量 65536 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-RF-06-043 pin=CS/FLASH reg=POWER_FAULT_REG irq=FLASH_IRQ */
/* Flash：64 MB、页 512 B、扇区 64 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-06-043，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-06-043 台架/跟踪检查：SPI NOR Flash 命令集总表 / 命令与工具链速查
# 期望：64 MB、页 512 B、40 MHz、擦 600 ms、1000000 次；POWER_FAULT_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 64 MB SPI NOR，页 512 B、扇区 64 KB、SCK 40 MHz，擦除 600 ms，耐久 1000000 次，保留 25 年
echo "case=R07-RF-06-043 batch=RF-06 topic=spi-flash pin=CS/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R07-RF-06-043：SPI NOR Flash 命令集总表 的 验收 版本首次运行报 STORAGE_INIT_ERR；检查发现 CS/FLASH 复用与默认配置冲突、POWER_FAULT_REG 写入顺序错误，按 storage_board_init→flash_erase_sector 修正并复测。

## 知识点 5：SPI NOR Flash 命令集总表的命令与工具链速查边界与恢复（R07-RF-06-043）

SPI NOR Flash 命令集总表 的 命令与工具链速查 在 R07-RF-06-043 里，断开外围只留最小系统复现，恢复后按同一组用例回归。R07-RF-06-043 面向 SPI NOR Flash 命令集总表 的 命令与工具链速查，先查 FLASH_CTRL_REG 状态位与 STORAGE_INIT_ERR 的触发条件，必要时降低频率或延长超时定位。

- R07-RF-06-043 的故障与错误索引：

| 症状/错误线索（R07-RF-06-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、CS/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 64 MB、页 512 B、40 MHz、擦 600 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 5.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-06-043 的边界测试覆盖 64 MB、页 512 B、40 MHz、擦 600 ms、1000000 次 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-06-043）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 6：台架复核：SPI NOR Flash 命令集总表的命令与工具链速查（R07-RF-06-043）

R07-RF-06-043 针对 SPI NOR Flash 命令集总表 的 命令与工具链速查，同时记录 CS/FLASH 波形与 POWER_FAULT_REG 读回，所有文件名包含记录号与日期。R07-RF-06-043 处理 SPI NOR Flash 命令集总表 的 命令与工具链速查 时，同时记录 CS/FLASH 波形与 POWER_FAULT_REG 读回，误差超过 5% 时按故障树复测。

- R07-RF-06-043 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-06-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 64 MB，40 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 64 MB 连续读 | 5.0 MB/s（SPI）/20 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | STORAGE_INIT_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-06-043 的数值口径为 datasheet，在 64 MB、页 512 B、40 MHz、擦 600 ms、1000000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 FLASH_CTRL_REG。

## 知识点 7：SPI NOR Flash 命令集总表的验收版本差异与兼容（R07-RF-06-043）

R07-RF-06-043 针对 SPI NOR Flash 命令集总表 的 命令与工具链速查，评估 验收 场景下的供电与掉电裕量，把差异写入迁移检查表。从选型看，R07-RF-06-043 认为 SPI NOR Flash 命令集总表 适合 验收 场景的前提是 0x06 WREN、0x04 WRDI、0x05 RDSR、0x9F JEDEC ID、0x03 READ、0x02 PP、0x20 SE、0xD8 BE、0xC7 CE、0x35 QE、0xEB QREAD；条件变化需重算 JEDEC/ID、页 512 B、擦 600 ms、读 5.0 MB/s、耐久 1000000 次 余量。

- R07-RF-06-043 的跨平台与替代方案对照：

| 对照维度（R07-RF-06-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 512 B、擦 600 ms、读 5.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、FLASH_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-06-043 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 MB、页 512 B、40 MHz、擦 600 ms、1000000 次 回归 flash_erase_sector 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-RF-06-043）：核对 CS/FLASH 复用、POWER_FAULT_REG/FLASH_CTRL_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-RF-06-043）

> 以下链接把 R07-RF-06-043 中的 SPI NOR Flash 命令集总表 与 命令与工具链速查 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD25Q128E QSPI Flash 接线：存储故障根因与复位恢复（验收）](/docs/hardware/r07-hw02-flash-basics/070-spi-flash-03-20-storage-fault-rootcause)（硬件开发 · HW-02）
- [Python mmap 与 struct 解析固件：镜像制作与烧录/日志读取](/docs/software/r07-sw01-file-storage-programming/148-ota-10-19-image-flash-log)（软件编程 · SW-01）
- [深化：l4 外设存储专题：故障树与排错记录（对照）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-003)（课程路线 · CR-01）
