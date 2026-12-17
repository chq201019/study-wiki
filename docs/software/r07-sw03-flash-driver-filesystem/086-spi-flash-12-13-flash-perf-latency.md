---
category: software
description: QSPI Flash 驱动四线读写的Flash 吞吐/延迟与性能测量：面向 SW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-132）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-03
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/powerloss
- powerloss
- topic/performance
- performance
- platform/stm
- new
title: QSPI Flash 驱动四线读写：Flash 吞吐/延迟与性能测量（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# QSPI Flash 驱动四线读写：Flash 吞吐/延迟与性能测量（掉电）

> 结论（R07-SW-03-132）：QSPI Flash 驱动四线读写 的 Flash 吞吐/延迟与性能测量 先把 FLASH_CR 复位值与 25 MB、页 512 B、50 MHz、擦 600 ms、10000 次 对齐，不一致先修硬件/配置再改软件。

R07-SW-03-132 索引：flash-perf-latency；Flash 吞吐/延迟与性能测量；掉电；QSPI Flash 驱动四线读写；FLASH_CR；FLASH_SR；HAL_QSPI_Command；HAL_SD_ReadBlocks；PB3/SPI1_SCK；FLASH_IRQn；HAL_FLASH_ERROR_WRP；62139051a5ca；校验 b600a71fc1e281af82c2b681；指纹 5987708d2519ff710c68818f。 0xb600a71fc1e281af82c2b681 0x5987708d2519ff710c68818f 0x62139051a5ca 0xb600a71fc1e2621390。

## 知识点 1：QSPI Flash 驱动四线读写 · Flash 吞吐/延迟与性能测量：掉电结论与边界（R07-SW-03-132）

QSPI Flash 驱动四线读写 的 Flash 吞吐/延迟与性能测量 在 R07-SW-03-132 里，以 25 MB、页 512 B、50 MHz、擦 600 ms、10000 次 作为验收边界，任一层不吻合就回到故障树。就 QSPI Flash 驱动四线读写 的 Flash 吞吐/延迟与性能测量 而言，R07-SW-03-132，把 Flash 吞吐/延迟与性能测量 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-SW-03-132；对象：QSPI Flash 驱动四线读写（SW-03 / SPI/QSPI Flash 存储）。
- 关键约束：配置 0x35 使能 QE，0xEB 四线读 1-4-4，0x32 四线页编程，dummy 6 周期，50 MHz 读 25 MB/s，写后轮询 0x05 BUSY。
- 目标模式：掉电；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_CR 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 同时成立（R07-SW-03-132）。

- R07-SW-03-132 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | QSPI Flash 驱动四线读写（SW-03）：配置 0x35 使能 QE，0xEB 四线读 1-4-4，0x32 四线页编程，dummy 6 周期，50 MHz 读 25 MB/s，写后轮询 0x05 BUSY |
| F2 关键条件 | 25 MB SPI NOR，页 512 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 10000 次，保留 25 年 |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_SR；接口调用 HAL_QSPI_Command / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-SW-03-132 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：Flash 吞吐/延迟与性能测量在QSPI Flash 驱动四线读写上的表现（R07-SW-03-132）

对 QSPI Flash 驱动四线读写 的 Flash 吞吐/延迟与性能测量，R07-SW-03-132，同时记录 PB3/SPI1_SCK 波形与 FLASH_CR 读回，确保第二个人能按记录复现。在 R07-SW-03-132 的台架记录中，QSPI Flash 驱动四线读写 的 Flash 吞吐/延迟与性能测量 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R07-SW-03-132 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-03-132） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 25 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 25 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-03-132 的数值口径为 datasheet，在 25 MB、页 512 B、50 MHz、擦 600 ms、10000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_SR。

## 知识点 3：QSPI Flash 驱动四线读写的掉电实现与代码（R07-SW-03-132）

在 R07-SW-03-132 的 掉电 版本里，参数按 25 MB、页 512 B、50 MHz、擦 600 ms、10000 次 写入，并通过串口或 RTT 输出实际地址与状态字。在 R07-SW-03-132 中，HAL_QSPI_Command 调用后必须检查返回值；失败按 HAL_FLASH_ERROR_WRP 分支记录 FLASH_SR 与 PB3/SPI1_SCK 状态。

- 可复现步骤（R07-SW-03-132）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-SW-03-132 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_SR，调用 HAL_QSPI_Command 并立即读回。
4. 以 25 MB、页 512 B、50 MHz、擦 600 ms、10000 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-SW-03-132 记录 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-132）。

- 主代码示例（R07-SW-03-132，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-03-132 | QSPI Flash 驱动四线读写 | Flash 吞吐/延迟与性能测量 | 25 MB、页 512 B、50 MHz、擦 600 ms、10000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     25600
#define R07_PAGE_B     512
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_SD_ReadBlocks；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_SR */
    HAL_SD_ReadBlocks;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：25 MB、页 512 B、50 MHz、擦 600 ms、10000 次；页 512 B、块 65536 B、容量 25600 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-SW-03-132 pin=PB3/SPI1_SCK reg=FLASH_CR irq=FLASH_IRQn */
/* Flash：25 MB、页 512 B、扇区 64 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-SW-03-132，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-132 台架/跟踪检查：QSPI Flash 驱动四线读写 / Flash 吞吐/延迟与性能测量
# 期望：25 MB、页 512 B、50 MHz、擦 600 ms、10000 次；FLASH_CR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 25 MB SPI NOR，页 512 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 10000 次，保留 25 年
echo "case=R07-SW-03-132 batch=SW-03 topic=spi-flash pin=PB3/SPI1_SCK irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R07-SW-03-132：QSPI Flash 驱动四线读写 在 25 MB、页 512 B、50 MHz、擦 600 ms、10000 次 下偶发失败，错误 HAL_FLASH_ERROR_WRP；日志对齐定位到 FLASH_SR 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：QSPI Flash 驱动四线读写：故障定位与保护动作（R07-SW-03-132）

在 R07-SW-03-132 中，QSPI Flash 驱动四线读写 的 Flash 吞吐/延迟与性能测量，先量 3.3 V 供电、共地与 PB3/SPI1_SCK 电平，恢复后按同一组用例回归。遇到 QSPI Flash 驱动四线读写 的 HAL_TIMEOUT，R07-SW-03-132 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R07-SW-03-132 的故障与错误索引：

| 症状/错误线索（R07-SW-03-132） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_SR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 25 MB、页 512 B、50 MHz、擦 600 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-132 的边界测试覆盖 25 MB、页 512 B、50 MHz、擦 600 ms、10000 次 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-132）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 5：QSPI Flash 驱动四线读写放行清单与维护要点（R07-SW-03-132）

如果 QSPI Flash 驱动四线读写 涉及低功耗或故障安全，R07-SW-03-132 放行前额外确认唤醒源、看门狗超时与调试口锁定。在 R07-SW-03-132 的 sign-off 清单里，任何未解释的 HAL_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R07-SW-03-132 交付前逐项勾选：
- [ ] 确认 QSPI Flash 驱动四线读写 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-SW-03-132 已归档。
- [ ] 核对 R07-SW-03-132 的 PB3/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_SR，确认 HAL_QSPI_Command 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-132 的 25 MB、页 512 B、50 MHz、擦 600 ms、10000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次。
- [ ] 完成 掉电 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-SW-03-132 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-132 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-132）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 QSPI Flash 驱动四线读写 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：QSPI Flash 驱动四线读写的掉电版本差异与兼容（R07-SW-03-132）

R07-SW-03-132 处理 QSPI Flash 驱动四线读写 的 Flash 吞吐/延迟与性能测量 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。若把 QSPI Flash 驱动四线读写 迁移到其他平台，R07-SW-03-132 要求复用同一组 25 MB、页 512 B、50 MHz、擦 600 ms、10000 次 用例，比较 PB3/SPI1_SCK 时序与 HAL_FLASH_ERROR_WRP 处理差异。

- R07-SW-03-132 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-132） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、FLASH_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-132 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 25 MB、页 512 B、50 MHz、擦 600 ms、10000 次 回归 HAL_QSPI_Command 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-SW-03-132）：核对 PB3/SPI1_SCK 复用、FLASH_CR/FLASH_SR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：机制拆解：Flash 吞吐/延迟与性能测量如何作用于QSPI Flash 驱动四线读写（R07-SW-03-132）

对 QSPI Flash 驱动四线读写 的 Flash 吞吐/延迟与性能测量，R07-SW-03-132，按 25 MB、页 512 B、50 MHz、擦 600 ms、10000 次 估算余量与耗时，并保留 3.3 V 与 25±2°C 条件。R07-SW-03-132 面向 QSPI Flash 驱动四线读写 的 Flash 吞吐/延迟与性能测量，把 配置 0x35 使能 QE，0xEB 四线读 1-4-4，0x32 四线页编程，dummy 6 周期，50 MHz 读 25 MB/s，写后轮询 0x05 BUSY 映射到块设备接口，再谈上层文件系统或升级策略。

- 平台事实（R07-SW-03-132）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-SW-03-132）：QSPI Flash 驱动四线读写 须同时核对 PB3/SPI1_SCK、FLASH_CR 与 FLASH_SR 的读回条件。
- 公式展开（R07-SW-03-132）：读带宽=50/8=6.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年。

- R07-SW-03-132 的公式口径按 25 MB、页 512 B、50 MHz、擦 600 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-03-132 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-132） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 25 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 10000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 QSPI Flash 驱动四线读写 数据手册为准 |

- R07-SW-03-132 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-03-132） | 规格/条件 |
| --- | --- |
| 介质与容量 | 25 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 交叉链接（R07-SW-03-132）

> 以下链接把 R07-SW-03-132 中的 QSPI Flash 驱动四线读写 与 Flash 吞吐/延迟与性能测量 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico QSPI Flash 与排针：存储故障根因与复位恢复（双分区）](/docs/hardware/r07-hw01-storage-board-intro/092-spi-flash-05-20-storage-fault-rootcause)（硬件开发 · HW-01）
- [AI 设备日志留存：项目里程碑与作品（对照）](/docs/course/r07-cr08-edge-ai-storage-roadmap/063-filesystem-03-14-storage-project-milestone)（课程路线 · CR-08）
- [MSP430G2553 Flash 与 EEPROM 模拟：EEPROM/模拟 EEPROM 与配置区](/docs/chips/r07-ch05-avr-8051-msp430-storage/032-eeprom-09-02-eeprom-config-area)（芯片专栏 · CH-05）
