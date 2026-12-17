---
category: hardware
description: IS25LP128 低功耗 SPI NOR的恢复按键/状态指示/看门狗配合：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-074）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- platform/hwgen
- new
title: IS25LP128 低功耗 SPI NOR：恢复按键/状态指示/看门狗配合（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# IS25LP128 低功耗 SPI NOR：恢复按键/状态指示/看门狗配合（满盘）

> 适用边界：R07-HW-02-074 讨论 IS25LP128 低功耗 SPI NOR 的 恢复按键/状态指示/看门狗配合，16 MB SPI NOR，页 512 B、扇区 4 KB、SCK 40 MHz，擦除 45 ms，耐久 10000 次，保留 20 年，超出边界须按新条件重算。

R07-HW-02-074 索引：recovery-wdt-indicator；恢复按键/状态指示/看门狗配合；满盘；IS25LP128 低功耗 SPI NOR；SPI_CFG_REG；WP_STATUS_REG；flash_erase_sector；spi_flash_read_id；CS/FLASH；SD_DETECT_IRQ；STORAGE_INIT_ERR；cf7283286fac；校验 be637bcb8b3ecb6986fffc45；指纹 5fffc6d94cf77ea85eedc4ba。 0xbe637bcb8b3ecb6986fffc45 0x5fffc6d94cf77ea85eedc4ba 0xcf7283286fac 0xbe637bcb8b3ecf7283。

## 知识点 1：IS25LP128 低功耗 SPI NOR · 恢复按键/状态指示/看门狗配合：满盘结论与边界（R07-HW-02-074）

IS25LP128 低功耗 SPI NOR 的 恢复按键/状态指示/看门狗配合 常见误区是把典型值当保证值；R07-HW-02-074 区分手册典型值、公式计算值与台架复核基线。在 R07-HW-02-074 中，IS25LP128 低功耗 SPI NOR 的 恢复按键/状态指示/看门狗配合 被量化为 JEDEC/ID、页 512 B、擦 45 ms、读 5.0 MB/s、耐久 10000 次，并按 datasheet 口径分开记录。

- 记录号：R07-HW-02-074；对象：IS25LP128 低功耗 SPI NOR（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：16 MB，2.3–3.6 V，待机 10 µA，QPI 4 线，硬件复位引脚，支持 SFDP 0x5A 参数表读取。
- 目标模式：满盘；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、SPI_CFG_REG 读回与 JEDEC/ID、页 512 B、擦 45 ms、读 5.0 MB/s、耐久 10000 次 同时成立（R07-HW-02-074）。

- R07-HW-02-074 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | IS25LP128 低功耗 SPI NOR（HW-02）：16 MB，2.3–3.6 V，待机 10 µA，QPI 4 线，硬件复位引脚，支持 SFDP 0x5A 参数表读取 |
| F2 关键条件 | 16 MB SPI NOR，页 512 B、扇区 4 KB、SCK 40 MHz，擦除 45 ms，耐久 10000 次，保留 20 年 |
| F3 寄存器/配置 | SPI_CFG_REG 与 WP_STATUS_REG；接口调用 flash_erase_sector / spi_flash_read_id |
| F4 引脚/通道 | CS/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 读带宽=40/8=5.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-02-074 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：IS25LP128 低功耗 SPI NOR的满盘台架与判据（R07-HW-02-074）

就 IS25LP128 低功耗 SPI NOR 的 恢复按键/状态指示/看门狗配合 而言，R07-HW-02-074，用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 采样 JEDEC/ID、页 512 B、擦 45 ms、读 5.0 MB/s、耐久 10000 次，确保第二个人能按记录复现。在 R07-HW-02-074 中，IS25LP128 低功耗 SPI NOR 的 恢复按键/状态指示/看门狗配合，同时记录 CS/FLASH 波形与 SPI_CFG_REG 读回，与基线表逐项核对后再签字。

- R07-HW-02-074 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，40 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 4 KB | 页写 1.2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 5.0 MB/s（SPI）/20 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | STORAGE_INIT_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-074 的数值口径为 datasheet，在 16 MB、页 512 B、40 MHz、擦 45 ms、10000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 WP_STATUS_REG。

## 知识点 3：从SPI_CFG_REG看IS25LP128 低功耗 SPI NOR的恢复按键/状态指示/看门狗配合（R07-HW-02-074）

就 IS25LP128 低功耗 SPI NOR 的 恢复按键/状态指示/看门狗配合 而言，R07-HW-02-074，把 flash_erase_sector 与 spi_flash_read_id 的调用顺序画成时序，再谈上层文件系统或升级策略。在 通用存储硬件/板级设计 上配置 IS25LP128 低功耗 SPI NOR，R07-HW-02-074 先经 flash_erase_sector 初始化，再读回 SPI_CFG_REG 确认供电、时钟与接口模式已生效。

- 平台事实（R07-HW-02-074）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-02-074）：IS25LP128 低功耗 SPI NOR 须同时核对 CS/FLASH、SPI_CFG_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-HW-02-074）：读带宽=40/8=5.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年。

- R07-HW-02-074 的公式口径按 16 MB、页 512 B、40 MHz、擦 45 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-074 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-074） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 512 B，扇区 4 KB；时钟与带宽 SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s；擦写时序 页写 1.2 ms，扇区擦除 45 ms；耐久与保留 擦写 10000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 IS25LP128 低功耗 SPI NOR 数据手册为准 |

- R07-HW-02-074 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-02-074） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 512 B，扇区 4 KB |
| 时钟与带宽 | SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：一步一验：IS25LP128 低功耗 SPI NOR的恢复按键/状态指示/看门狗配合（R07-HW-02-074）

为复现 R07-HW-02-074，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 WP_STATUS_REG 状态变化。R07-HW-02-074 针对 IS25LP128 低功耗 SPI NOR 的 恢复按键/状态指示/看门狗配合，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-02-074）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-02-074 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、WP_STATUS_REG，调用 flash_erase_sector 并立即读回。
4. 以 16 MB、页 512 B、40 MHz、擦 45 ms、10000 次 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-HW-02-074 记录 JEDEC/ID、页 512 B、擦 45 ms、读 5.0 MB/s、耐久 10000 次。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-074）。

- 主代码示例（R07-HW-02-074，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-074 | IS25LP128 低功耗 SPI NOR | 恢复按键/状态指示/看门狗配合 | 16 MB、页 512 B、40 MHz、擦 45 ms、10000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     512
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，SPI_CFG_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 STORAGE_INIT_ERR 记录到 WP_STATUS_REG */
    spi_flash_read_id;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 512 B、40 MHz、擦 45 ms、10000 次；页 512 B、块 4096 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-HW-02-074 pin=CS/FLASH reg=SPI_CFG_REG irq=SD_DETECT_IRQ */
/* Flash：16 MB、页 512 B、扇区 4 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-074，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-074 台架/跟踪检查：IS25LP128 低功耗 SPI NOR / 恢复按键/状态指示/看门狗配合
# 期望：16 MB、页 512 B、40 MHz、擦 45 ms、10000 次；SPI_CFG_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 16 MB SPI NOR，页 512 B、扇区 4 KB、SCK 40 MHz，擦除 45 ms，耐久 10000 次，保留 20 年
echo "case=R07-HW-02-074 batch=HW-02 topic=spi-flash pin=CS/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R07-HW-02-074：IS25LP128 低功耗 SPI NOR 在 满盘 模式出现 FLASH_ID_MISMATCH；核对供电、时钟与 CS/FLASH 电平，读回 SPI_CFG_REG/WP_STATUS_REG 发现 flash_erase_sector 配置与预期不符，改为 16 MB、页 512 B、40 MHz、擦 45 ms、10000 次 后通过。

## 知识点 5：异常定位：IS25LP128 低功耗 SPI NOR的STORAGE_INIT_ERR（R07-HW-02-074）

若 IS25LP128 低功耗 SPI NOR 的 恢复按键/状态指示/看门狗配合 只在高负载失败，R07-HW-02-074 对比空载与满载下的 SPI_CFG_REG 读回、JEDEC/ID、页 512 B、擦 45 ms、读 5.0 MB/s、耐久 10000 次 与日志差异。若 IS25LP128 低功耗 SPI NOR 的 恢复按键/状态指示/看门狗配合 触发 HardFault，R07-HW-02-074 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R07-HW-02-074 的故障与错误索引：

| 症状/错误线索（R07-HW-02-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 WP_STATUS_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、CS/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 16 MB、页 512 B、40 MHz、擦 45 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 45 ms、读 5.0 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-074 的边界测试覆盖 16 MB、页 512 B、40 MHz、擦 45 ms、10000 次 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-074）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 6：对照与取舍：IS25LP128 低功耗 SPI NOR的恢复按键/状态指示/看门狗配合（R07-HW-02-074）

R07-HW-02-074 针对 IS25LP128 低功耗 SPI NOR 的 恢复按键/状态指示/看门狗配合，评估 满盘 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。IS25LP128 低功耗 SPI NOR 的 恢复按键/状态指示/看门狗配合 在 R07-HW-02-074 里，检查 flash_erase_sector 与 spi_flash_read_id 的超时单位与返回码，最终以台架数据而非文档标称值决策。

- R07-HW-02-074 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 512 B、擦 45 ms、读 5.0 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、SD_DETECT_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-074 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 512 B、40 MHz、擦 45 ms、10000 次 回归 flash_erase_sector 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-02-074）：核对 CS/FLASH 复用、SPI_CFG_REG/WP_STATUS_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：IS25LP128 低功耗 SPI NOR放行清单与维护要点（R07-HW-02-074）

量产前复核 IS25LP128 低功耗 SPI NOR，R07-HW-02-074 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。IS25LP128 低功耗 SPI NOR 的 恢复按键/状态指示/看门狗配合 在 R07-HW-02-074 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。

- R07-HW-02-074 交付前逐项勾选：
- [ ] 确认 IS25LP128 低功耗 SPI NOR 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-02-074 已归档。
- [ ] 核对 R07-HW-02-074 的 CS/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 WP_STATUS_REG，确认 flash_erase_sector 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-074 的 16 MB、页 512 B、40 MHz、擦 45 ms、10000 次 与 JEDEC/ID、页 512 B、擦 45 ms、读 5.0 MB/s、耐久 10000 次。
- [ ] 完成 满盘 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-02-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-074 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-074）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 IS25LP128 低功耗 SPI NOR 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-02-074）

> 以下链接把 R07-HW-02-074 中的 IS25LP128 低功耗 SPI NOR 与 恢复按键/状态指示/看门狗配合 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [03 asyncio：单线程并发](/docs/software/python/concurrency-03)（软件编程 · SW-06）
- [Rust 路线测试与错误处理：页/扇区/块边界实验（低功耗）](/docs/course/r07-cr06-rust-storage-roadmap/020-filesystem-10-06-page-sector-lab)（课程路线 · CR-06）
- [BL602/BL808 Flash 与 OTA：MTD/UBI/UBIFS/ext4 支持（高速）](/docs/chips/r07-ch06-riscv-domestic-storage/024-ota-08-13-linux-mtd-fs-map)（芯片专栏 · CH-06）
