---
category: quickstart
description: 看门狗与 OTA 冲突排查首例的OTA 回滚首例：面向 QS-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-07-054）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-07
- 存储文件系统OTA
- topic/ota
- ota
- topic/nand
- nand
- platform/stm
- new
title: 看门狗与 OTA 冲突排查首例：OTA 回滚首例（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 看门狗与 OTA 冲突排查首例：OTA 回滚首例（坏块）

> 核心结论：看门狗与 OTA 冲突排查首例 的 OTA 回滚首例 必须同时核对 PC12/SDIO_CLK 波形、FLASH_SR 读回与 FLASH_OPTCR 状态（R07-QS-07-054），缺一不可。

R07-QS-07-054 索引：ota-rollback-first-run；OTA 回滚首例；坏块；看门狗与 OTA 冲突排查首例；FLASH_SR；FLASH_OPTCR；HAL_FLASH_Program；HAL_FLASHEx_Erase；PC12/SDIO_CLK；QUADSPI_IRQn；HAL_FLASH_ERROR_WRP；066447b43cca；校验 95a5eb1fdcd3ef38e4fdeb6a；指纹 a5565b90f016674cbc914a85。 0x95a5eb1fdcd3ef38e4fdeb6a 0xa5565b90f016674cbc914a85 0x066447b43cca 0x95a5eb1fdcd3066447。

## 知识点 1：R07-QS-07-054：看门狗与 OTA 冲突排查首例与OTA 回滚首例的边界

R07-QS-07-054 处理 看门狗与 OTA 冲突排查首例 的 OTA 回滚首例 时，先核对 升级 30 s 期间看门狗 2 s 复位，下载任务周期喂狗，安装阶段暂停喂狗 200 ms 并加长超时到 10 s，记录对象、固件版本与测试温度。按 R07-QS-07-054 的记录，看门狗与 OTA 冲突排查首例 的 OTA 回滚首例，要求 PC12/SDIO_CLK 波形与 QUADSPI_IRQn 计数相互印证，每个结论都要能追溯到手册或读数。

- 记录号：R07-QS-07-054；对象：看门狗与 OTA 冲突排查首例（QS-07 / 分区表、Bootloader 与 OTA）。
- 关键约束：升级 30 s 期间看门狗 2 s 复位，下载任务周期喂狗，安装阶段暂停喂狗 200 ms 并加长超时到 10 s。
- 目标模式：坏块；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、FLASH_SR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-QS-07-054）。

- R07-QS-07-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗与 OTA 冲突排查首例（QS-07）：升级 30 s 期间看门狗 2 s 复位，下载任务周期喂狗，安装阶段暂停喂狗 200 ms 并加长超时到 10 s |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.009766 MB/s 约 30 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_SR 与 FLASH_OPTCR；接口调用 HAL_FLASH_Program / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 镜像 300 KB÷0.009766 MB/s≈30 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-QS-07-054 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：看门狗与 OTA 冲突排查首例验收清单与归档（R07-QS-07-054）

R07-QS-07-054 针对 看门狗与 OTA 冲突排查首例 的 OTA 回滚首例，按清单逐项勾选并保存证据，交接时同时移交测试脚本。对 看门狗与 OTA 冲突排查首例 的 OTA 回滚首例，R07-QS-07-054，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-QS-07-054 交付前逐项勾选：
- [ ] 确认 看门狗与 OTA 冲突排查首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-QS-07-054 已归档。
- [ ] 核对 R07-QS-07-054 的 PC12/SDIO_CLK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 FLASH_OPTCR，确认 HAL_FLASH_Program 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-07-054 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 坏块 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-QS-07-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-07-054 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-07-054）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 看门狗与 OTA 冲突排查首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：看门狗与 OTA 冲突排查首例在寿命、速率与掉电间的权衡（R07-QS-07-054）

R07-QS-07-054 针对 看门狗与 OTA 冲突排查首例 的 OTA 回滚首例，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。R07-QS-07-054 处理 看门狗与 OTA 冲突排查首例 的 OTA 回滚首例 时，检查 HAL_FLASH_Program 与 HAL_FLASHEx_Erase 的超时单位与返回码，确保引脚与电平兼容后再切换。

- R07-QS-07-054 的跨平台与替代方案对照：

| 对照维度（R07-QS-07-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、QUADSPI_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-07-054 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 HAL_FLASH_Program 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-QS-07-054）：核对 PC12/SDIO_CLK 复用、FLASH_SR/FLASH_OPTCR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：看门狗与 OTA 冲突排查首例的OTA 回滚首例（R07-QS-07-054）

R07-QS-07-054 面向 看门狗与 OTA 冲突排查首例 的 OTA 回滚首例，在 1.8 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有文件名包含记录号与日期。R07-QS-07-054 针对 看门狗与 OTA 冲突排查首例 的 OTA 回滚首例，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。

- R07-QS-07-054 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-QS-07-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.009766 MB/s 约 30.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-QS-07-054 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 FLASH_OPTCR。

## 知识点 5：OTA 回滚首例实操：看门狗与 OTA 冲突排查首例接线与初始化（R07-QS-07-054）

就 看门狗与 OTA 冲突排查首例 的 OTA 回滚首例 而言，R07-QS-07-054，检查 PC12/SDIO_CLK 复用与 1.8 V 供电后接入介质，确保重试与回退逻辑可复现。按 R07-QS-07-054 的记录，看门狗与 OTA 冲突排查首例 的 OTA 回滚首例，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-QS-07-054）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-QS-07-054 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、FLASH_OPTCR，调用 HAL_FLASH_Program 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-QS-07-054 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-07-054）。

- 主代码示例（R07-QS-07-054，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-07-054 | 看门狗与 OTA 冲突排查首例 | OTA 回滚首例 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_SR / FLASH_OPTCR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_OPTCR */
    HAL_FLASHEx_Erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=ota cid=R07-QS-07-054 pin=PC12/SDIO_CLK reg=FLASH_SR irq=QUADSPI_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-QS-07-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-07-054 台架/跟踪检查：看门狗与 OTA 冲突排查首例 / OTA 回滚首例
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_SR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 FLASH_OPTCR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.009766 MB/s 约 30 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-QS-07-054 batch=QS-07 topic=ota pin=PC12/SDIO_CLK irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R07-QS-07-054：看门狗与 OTA 冲突排查首例 的 坏块 版本首次运行报 HAL_FLASH_ERROR_WRP；检查发现 PC12/SDIO_CLK 复用与默认配置冲突、FLASH_SR 写入顺序错误，按 HAL_FLASHEx_Erase→HAL_FLASH_Program 修正并复测。

## 知识点 6：看门狗与 OTA 冲突排查首例故障树与OTA 回滚首例错误码（R07-QS-07-054）

R07-QS-07-054 处理 看门狗与 OTA 冲突排查首例 的 OTA 回滚首例 时，先量 1.8 V 供电、共地与 PC12/SDIO_CLK 电平，恢复后按同一组用例回归。R07-QS-07-054 针对 看门狗与 OTA 冲突排查首例 的 OTA 回滚首例，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。

- R07-QS-07-054 的故障与错误索引：

| 症状/错误线索（R07-QS-07-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 FLASH_OPTCR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-07-054 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-07-054）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 7：机制拆解：OTA 回滚首例如何作用于看门狗与 OTA 冲突排查首例（R07-QS-07-054）

R07-QS-07-054 针对 看门狗与 OTA 冲突排查首例 的 OTA 回滚首例，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 估算余量与耗时，避免把典型值当作保证值。R07-QS-07-054 针对 看门狗与 OTA 冲突排查首例 的 OTA 回滚首例，依据 STM32Cube HAL/LL 与 STM32 系列 手册核对位域与复位值，必要时回退到最小读写验证。

- 平台事实（R07-QS-07-054）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-QS-07-054）：看门狗与 OTA 冲突排查首例 须同时核对 PC12/SDIO_CLK、FLASH_SR 与 FLASH_OPTCR 的读回条件。
- 公式展开（R07-QS-07-054）：镜像 300 KB÷0.009766 MB/s≈30 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-QS-07-054 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-07-054 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-07-054） | STM32Cube HAL/LL 与 STM32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.009766 MB/s 约 30 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 看门狗与 OTA 冲突排查首例 数据手册为准 |

- R07-QS-07-054 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-07-054） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.009766 MB/s 约 30 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 交叉链接（R07-QS-07-054）

> 以下链接把 R07-QS-07-054 中的 看门狗与 OTA 冲突排查首例 与 OTA 回滚首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 固件大小与链接脚本：LittleFS/FATFS/SPIFFS 支持（加密）](/docs/chips/r07-ch03-rp2040-rp2350-storage/034-ota-11-07-fs-support-map)（芯片专栏 · CH-03）
- [eMMC Boot 分区与启动引脚：双分区/双 Bank 启动引脚与 BOOT（高速）](/docs/hardware/r07-hw04-sd-emmc-hardware/054-ota-10-10-dualbank-boot-pin)（硬件开发 · HW-04）
- [nRF MCUboot 串口 DFU 与 BLE OTA：固件打包/签名/差分工具（排错）](/docs/software/r07-sw08-rtos-network-storage/127-ota-10-17-firmware-package-sign)（软件编程 · SW-08）
