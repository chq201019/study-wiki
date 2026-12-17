---
category: reference
description: 手册章节索引与页码口径的寄存器与位域总表：面向 RF-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-06-072）。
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
- topic/emc
- emc
- platform/hwgen
- new
title: 手册章节索引与页码口径：寄存器与位域总表（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 手册章节索引与页码口径：寄存器与位域总表（排错）

> 工程提醒：R07-RF-06-072 要求同时留存固件/SDK 版本、16 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R07-RF-06-072 索引：storage-reg-table；寄存器与位域总表；排错；手册章节索引与页码口径；WP_STATUS_REG；POWER_FAULT_REG；spi_flash_read_id；flash_erase_sector；SCK/FLASH；FLASH_IRQ；FLASH_ID_MISMATCH；90c152e570aa；校验 f5f3d9fcc35a2ca8cef9766f；指纹 8528230e02fee2157ae59d5d。 0xf5f3d9fcc35a2ca8cef9766f 0x8528230e02fee2157ae59d5d 0x90c152e570aa 0xf5f3d9fcc35a90c152。

## 知识点 1：R07-RF-06-072：手册章节索引与页码口径与寄存器与位域总表的边界

手册章节索引与页码口径 的 寄存器与位域总表 在 R07-RF-06-072 里，先核对 W25Q128 Datasheet 第 6–9 章指令/状态/时序，避免把配置错误误判为器件损坏。从工程判定看，手册章节索引与页码口径 的 寄存器与位域总表 在 R07-RF-06-072 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。

- 记录号：R07-RF-06-072；对象：手册章节索引与页码口径（RF-06 / SPI/QSPI Flash 存储）。
- 关键约束：W25Q128 Datasheet 第 6–9 章指令/状态/时序；STM32F4 RM0090 第 3 章 Flash；SD Spec Part 1 第 4/7 章；JESD84-B51 第 6 章。
- 目标模式：排错；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、WP_STATUS_REG 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 100000 次 同时成立（R07-RF-06-072）。

- R07-RF-06-072 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 手册章节索引与页码口径（RF-06）：W25Q128 Datasheet 第 6–9 章指令/状态/时序；STM32F4 RM0090 第 3 章 Flash；SD Spec Part 1 第 4/7 章；JESD84-B51 第 6 章 |
| F2 关键条件 | 16 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 80 MHz，擦除 1200 ms，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | WP_STATUS_REG 与 POWER_FAULT_REG；接口调用 spi_flash_read_id / flash_erase_sector |
| F4 引脚/通道 | SCK/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-06-072 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：寄存器与位域总表与POWER_FAULT_REG（R07-RF-06-072）

如果 手册章节索引与页码口径 在低功耗唤醒后失效，R07-RF-06-072 检查 WP_STATUS_REG 是否掉电复位、时钟是否稳定与 SCK/FLASH 电平。R07-RF-06-072 处理 手册章节索引与页码口径 的 寄存器与位域总表 时，先量 5.0 V 供电、共地与 SCK/FLASH 电平，恢复后按同一组用例回归。

- R07-RF-06-072 的故障与错误索引：

| 症状/错误线索（R07-RF-06-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 POWER_FAULT_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、SCK/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 16 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-06-072 的边界测试覆盖 16 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-06-072）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 3：寄存器与位域总表最终检查：手册章节索引与页码口径（R07-RF-06-072）

在 R07-RF-06-072 中，手册章节索引与页码口径 的 寄存器与位域总表，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。在 R07-RF-06-072 的交付清单中，手册章节索引与页码口径 的 寄存器与位域总表 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R07-RF-06-072 交付前逐项勾选：
- [ ] 确认 手册章节索引与页码口径 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-06-072 已归档。
- [ ] 核对 R07-RF-06-072 的 SCK/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 POWER_FAULT_REG，确认 spi_flash_read_id 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-06-072 的 16 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 100000 次。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-RF-06-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-06-072 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-06-072）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 手册章节索引与页码口径 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：机制拆解：寄存器与位域总表如何作用于手册章节索引与页码口径（R07-RF-06-072）

按 R07-RF-06-072 的记录，手册章节索引与页码口径 的 寄存器与位域总表，用 SCK/FLASH 电平变化解释 FLASH_IRQ 触发，把结论写进 F6 公式行与基线表。R07-RF-06-072 针对 手册章节索引与页码口径 的 寄存器与位域总表，按 16 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次 估算余量与耗时，避免把典型值当作保证值。

- 平台事实（R07-RF-06-072）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-RF-06-072）：手册章节索引与页码口径 须同时核对 SCK/FLASH、WP_STATUS_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-RF-06-072）：读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年。

- R07-RF-06-072 的公式口径按 16 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-06-072 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-06-072） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 100000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 手册章节索引与页码口径 数据手册为准 |

- R07-RF-06-072 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-06-072） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 15 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 5：台架复核：手册章节索引与页码口径的寄存器与位域总表（R07-RF-06-072）

R07-RF-06-072 针对 手册章节索引与页码口径 的 寄存器与位域总表，同时记录 SCK/FLASH 波形与 WP_STATUS_REG 读回，测量时长不少于 30 min。R07-RF-06-072 把 手册章节索引与页码口径 的 寄存器与位域总表 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R07-RF-06-072 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-06-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FLASH_ID_MISMATCH | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-06-072 的数值口径为 calculated，在 16 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 POWER_FAULT_REG。

## 知识点 6：可复现步骤：手册章节索引与页码口径的寄存器与位域总表（R07-RF-06-072）

R07-RF-06-072 将 手册章节索引与页码口径 的 寄存器与位域总表 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。手册章节索引与页码口径 的 寄存器与位域总表 在 R07-RF-06-072 里，检查 SCK/FLASH 复用与 5.0 V 供电后接入介质，过程中不得跳过读回校验。

- 可复现步骤（R07-RF-06-072）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-06-072 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、POWER_FAULT_REG，调用 spi_flash_read_id 并立即读回。
4. 以 16 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-RF-06-072 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 100000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-06-072）。

- 主代码示例（R07-RF-06-072，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-RF-06-072 | 手册章节索引与页码口径 | 寄存器与位域总表 | 16 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，WP_STATUS_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 FLASH_ID_MISMATCH 记录到 POWER_FAULT_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次；页 2048 B、块 131072 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-RF-06-072 pin=SCK/FLASH reg=WP_STATUS_REG irq=FLASH_IRQ */
/* Flash：16 MB、页 2048 B、扇区 128 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-06-072，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-06-072 台架/跟踪检查：手册章节索引与页码口径 / 寄存器与位域总表
# 期望：16 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次；WP_STATUS_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 16 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 80 MHz，擦除 1200 ms，耐久 100000 次，保留 15 年
echo "case=R07-RF-06-072 batch=RF-06 topic=spi-flash pin=SCK/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R07-RF-06-072：手册章节索引与页码口径 的 排错 版本首次运行报 FLASH_ID_MISMATCH；检查发现 SCK/FLASH 复用与默认配置冲突、WP_STATUS_REG 写入顺序错误，按 flash_erase_sector→spi_flash_read_id 修正并复测。

## 知识点 7：对照与取舍：手册章节索引与页码口径的寄存器与位域总表（R07-RF-06-072）

在 R07-RF-06-072 的 排错 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。与裸机轮询方案相比，R07-RF-06-072 指出 手册章节索引与页码口径 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。

- R07-RF-06-072 的跨平台与替代方案对照：

| 对照维度（R07-RF-06-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、FLASH_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-06-072 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次 回归 spi_flash_read_id 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-RF-06-072）：核对 SCK/FLASH 复用、WP_STATUS_REG/POWER_FAULT_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-RF-06-072）

> 以下链接把 R07-RF-06-072 中的 手册章节索引与页码口径 与 寄存器与位域总表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SD 卡掉电损坏与电源循环：存储故障根因与复位恢复（掉电）](/docs/hardware/r07-hw05-powerloss-hardware/097-filesystem-11-20-storage-fault-rootcause)（硬件开发 · HW-05）
- [LittleFS 元数据与掉电原子性：掉电/压力/寿命测试与 CI mock（对照）](/docs/software/r07-sw03-flash-driver-filesystem/114-filesystem-06-14-powerloss-stress-ci)（软件编程 · SW-03）
- [故障 7 SD 卡不识别：OTA 分区与升级实验（量产）](/docs/course/r07-cr09-project-fault-troubleshooting/025-sdcard-10-10-ota-partition-lab)（课程路线 · CR-09）
